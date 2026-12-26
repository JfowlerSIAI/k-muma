#!/usr/bin/env python3
"""Advisory notes between two trusted agents on one local machine.

Use a private folder per pair, never a live synced or network folder. Roles
and run IDs help coordinate concurrent runs. They do not authenticate agents.
No message grants authority or runs an action.
"""

import argparse
from contextlib import closing
import json
import os
from pathlib import Path
import re
import sqlite3
import sys


TRANSITIONS = {
    "take": ("claimed", {"open"}),
    "reply": ("replied", {"claimed"}),
    "hold": ("pausing", {"open", "claimed"}),
    "ack": ("paused", {"pausing"}),
    "revise": ("open", {"open", "paused", "replied"}),
    "close": ("closed", {"open", "paused", "replied"}),
}


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="private folder, created by the first request")
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("inbox", help="list pending notes without consuming them").add_argument(
        "role", choices=("prime", "peer")
    )
    actions.add_parser("changes", help="show the latest state of changed IDs, without note text").add_argument(
        "--since", type=int, default=0, help="last cursor handled for this pair (default: start from zero)"
    )
    actions.add_parser("audit", help="list all unfinished items, including claimed and held work")
    actions.add_parser("prune", help="clear note bodies 7 days after closure, keeping retired IDs")
    for action, help_text in (
        ("show", "read the current note, even when held or closed"),
        ("request", "prime opens a new ID at revision 1"),
        ("offer", "peer sends an observation directly to the prime's inbox"),
        ("take", "peer claims work with a unique run ID before starting"),
        ("reply", "peer returns a result or blocker for a claimed request"),
        ("hold", "prime requests a pause and waits for acknowledgment"),
        ("ack", "peer confirms a stop and records any prior action"),
        ("revise", "prime replaces the brief and opens it again, clearing any reply"),
        ("close", "prime retires the ID permanently"),
    ):
        cmd = actions.add_parser(action, help=help_text)
        cmd.add_argument("id")
        if action in TRANSITIONS:
            cmd.add_argument("rev", type=int, help="current revision from inbox or show")
        if action in ("take", "reply", "ack"):
            cmd.add_argument("run_id", metavar="RUN-ID")
        if action == "revise":
            cmd.add_argument("--resume", action="store_true", help="reopen a paused job after the person agrees")
        if action in ("request", "offer", "reply", "ack", "revise"):
            cmd.add_argument("text", nargs=argparse.REMAINDER, help="one note, or - to read stdin")
    args = parser.parse_args()
    for key in ("id", "run_id"):
        if hasattr(args, key) and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", getattr(args, key)):
            parser.error("use a short ID like T17 or travel-2026-12-25")
    if hasattr(args, "text"):
        if len(args.text) != 1:
            parser.error("supply one quoted note or use - for stdin")
        args.text = sys.stdin.read() if args.text[0] == "-" else args.text[0]
        if not args.text.strip():
            parser.error("provide a nonempty note")
    return args


def changes(db, since):
    # Set up on first use, including notes from older relay versions. Keep one
    # position per ID. Timestamps can tie and pruning does not change a revision.
    db.execute("BEGIN IMMEDIATE")
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='positions'").fetchone():
        db.execute("CREATE TABLE positions (seq INTEGER PRIMARY KEY AUTOINCREMENT, id TEXT UNIQUE)")
        db.execute("INSERT INTO positions(id) SELECT id FROM notes ORDER BY id")
        for name, event in (("added", "INSERT"), ("updated", "UPDATE OF rev")):
            db.execute(f"""CREATE TRIGGER {name} AFTER {event} ON notes BEGIN
                INSERT OR REPLACE INTO positions(id) VALUES (NEW.id);
            END""")
    cursor = db.execute("SELECT COALESCE(MAX(seq), 0) FROM positions").fetchone()[0]
    if not 0 <= since <= cursor:
        raise ValueError("invalid cursor for this pair, read changes from zero")
    rows = db.execute("""SELECT notes.id, rev, status FROM positions JOIN notes USING (id)
        WHERE seq > ? ORDER BY seq""", (since,))
    return {"cursor": cursor, "changes": [dict(row) for row in rows]}


def exchange(db, a):
    if a.action == "changes":
        return changes(db, a.since)
    if a.action == "audit":
        return [dict(row) for row in db.execute("SELECT * FROM notes WHERE status != 'closed' ORDER BY updated_utc, id")]
    if a.action == "inbox":
        statuses = ("pausing", "open") if a.role == "peer" else ("paused", "replied")
        rows = db.execute("""SELECT * FROM notes WHERE status IN (?, ?)
            ORDER BY status = 'pausing' DESC, updated_utc, id""", statuses)
        return [dict(row) for row in rows]

    # Serialize the fresh read and the state change, including the first insert.
    if a.action != "show":
        db.execute("BEGIN IMMEDIATE")
    if a.action == "prune":
        changed = db.execute("""UPDATE notes SET request = NULL, reply = NULL, run_id = NULL
            WHERE status = 'closed' AND (request IS NOT NULL OR reply IS NOT NULL)
            AND updated_utc <= datetime('now', '-7 days')""")
        return {"pruned": changed.rowcount}
    if a.action in ("request", "offer"):
        db.execute("""CREATE TABLE IF NOT EXISTS notes (
            id TEXT PRIMARY KEY, rev INTEGER, status TEXT, run_id TEXT, request TEXT, reply TEXT,
            updated_utc TEXT DEFAULT CURRENT_TIMESTAMP)""")
        new = ("open", a.text, None) if a.action == "request" else ("replied", None, a.text)
        db.execute("INSERT OR IGNORE INTO notes (id, rev, status, request, reply) VALUES (?, 1, ?, ?, ?)",
                   (a.id, *new))
    query = "SELECT * FROM notes WHERE id = ?"
    row = db.execute(query, (a.id,)).fetchone()
    if not row:
        raise ValueError("unknown ID")
    note = dict(row)
    if a.action == "show":
        return note
    if a.action in ("request", "offer"):
        if note["status"] == "closed":
            raise ValueError("retired ID")
        if note["rev"] != 1 or (note["status"], note["request"], note["reply"]) != new:
            raise ValueError("ID already in use, read the current note with show")
        return note

    status, allowed = TRANSITIONS[a.action]
    run, brief, reply = note["run_id"], note["request"], note["reply"]
    if a.action == "take":
        run = a.run_id
    elif a.action == "revise":
        run, brief, reply = None, ("RESUME " if a.resume else "") + a.text, None
    elif a.action in ("reply", "ack"):
        if run is not None and run != a.run_id:
            raise ValueError("run ID does not match the claim")
        run, reply = a.run_id, a.text
    previous = (note["status"], note["run_id"], note["request"], note["reply"])
    # A successful take must mean this invocation acquired the claim.
    if a.action != "take" and 0 < a.rev == note["rev"] - 1 and (status, run, brief, reply) == previous:
        return note  # Exact retry of the most recent change.
    if a.rev != note["rev"]:
        raise ValueError("stale revision, read the current note with show")
    if note["status"] not in allowed:
        raise ValueError(f"cannot {a.action} a {note['status']} note")
    if a.action == "revise" and a.resume != (note["status"] == "paused"):
        if a.resume:
            raise ValueError("--resume requires an acknowledged hold")
        raise ValueError("job is paused, use revise --resume only after the person approves")
    db.execute("""UPDATE notes SET rev = rev + 1, status = ?, run_id = ?, request = ?, reply = ?,
                  updated_utc = CURRENT_TIMESTAMP WHERE id = ?""", (status, run, brief, reply, a.id))
    return dict(db.execute(query, (a.id,)).fetchone())


def main():
    a = arguments()
    if os.name != "posix":
        raise ValueError("the relay requires a POSIX host")
    os.umask(0o077)
    if a.action in ("request", "offer"):
        a.folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = a.folder.lstat()
    if not a.folder.is_dir() or a.folder.is_symlink() or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("choose a private folder owned by you (mode 700)")
    path = a.folder / "relay.sqlite3"
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError("expected a regular file")
    if path.exists():
        info = path.stat()
        if info.st_uid != os.getuid() or info.st_mode & 0o077:
            raise ValueError("expected a private relay database")
    elif a.action not in ("request", "offer"):
        raise ValueError("expected a local relay database, start with request")
    with closing(sqlite3.connect(path)) as db, db:
        db.row_factory = sqlite3.Row
        result = exchange(db, a)
    print(json.dumps(result))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, sqlite3.Error) as error:
        sys.exit(f"relay: {error}")
