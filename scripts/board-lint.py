#!/usr/bin/env python3
"""Validate Agent Board card frontmatter. Stdlib only.

Usage: board-lint.py <tasks-folder>
Checks every .md card (except the board index and the card template) for:
  - parseable frontmatter with the required keys
  - Status in the seven lifecycle values
  - Owner present and non-empty
  - Summary present and non-empty
  - Effort in S/M/L/XL and Intelligence in High/Medium/Low when present
  - Blocked reason present when Status is Blocked on Human or Waiting
  - YYYY-MM-DD dates on cards in the human lane
Missing verification is a warning. Exit code 1 only when a card fails.

Use the separate --changes [COMMIT] mode on a synced Git board for a short
list of edits and time-sensitive cards. This read neither lints nor claims.
"""
import argparse
from datetime import date, timedelta
import json
import os
from pathlib import Path
import re
import subprocess
import sys

STATUSES = {
    "Inbox", "Ready", "In progress", "Waiting",
    "Blocked on Human", "Human to do", "Done",
}
EFFORTS = {"S", "M", "L", "XL"}
INTELLIGENCE = {"High", "Medium", "Low"}
SKIP = {"Agent Task Board — index.md", "card-template.md"}


def scalar(key, value):
    # A quoted source like "#412 on the tracker" is text, not a comment.
    quoted = re.fullmatch(r"""(["'])(.*)\1(?:\s+#.*)?""", value)
    if quoted:
        return quoted.group(2).strip()
    value = re.split(r"(?:^|\s)#", value, maxsplit=1)[0].strip()
    if value.lower() in ("~", "null"):
        return ""
    if key == "Verified against" and (
        value.lower() in ("true", "false") or value.startswith(("[", "{"))
        or re.fullmatch(r"[+-]?\d+(\.\d+)?", value)
    ):
        return ""
    return value


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    current = None
    for line in text[4:end].splitlines():
        m = re.match(r"""^(["']?)([A-Za-z ]+)\1:\s*(.*)$""", line)
        if m:
            current = m.group(2).strip()
            fields[current] = scalar(current, m.group(3).strip())
        elif line.lstrip().startswith("- ") and current in ("Owner", "Watch issue"):
            fields[current] = (fields[current] + " " + line.lstrip()[2:].strip()).strip()
    return fields


def card_date(raw):
    day = date.fromisoformat(raw)
    if day.isoformat() != raw:
        raise ValueError
    return day


def check_agenda(fields, problems, warnings):
    missing = [key for key in ("Verified", "Verified against") if not fields.get(key)]
    if missing:
        warnings.append(f"Needs verification. Missing {' and '.join(missing)}.")
    dates = {}
    for key in ("Verified", "Deferred until", "Do by", "Last update"):
        raw = fields.get(key)
        if not raw:
            continue
        try:
            day = card_date(raw)
        except ValueError:
            problems.append(f"{key} needs a date in YYYY-MM-DD format")
        else:
            dates[key] = day
            if key == "Verified" and day > date.today():
                problems.append("Verified cannot be in the future")
    verified, deferred = dates.get("Verified"), dates.get("Deferred until")
    if deferred and dates.get("Do by") and deferred > dates["Do by"]:
        warnings.append("Deferred past the due date. Check the deadline.")
    if verified and deferred and verified < deferred <= date.today():
        warnings.append("Recheck source now that the deferral has ended.")


def lint(path, warnings=None):
    fields = parse_frontmatter(path.read_text(encoding="utf-8"))
    if fields is None:
        return ["no parseable frontmatter"]
    problems = []
    status = fields.get("Status", "")
    if status not in STATUSES:
        problems.append(f"Status {status!r} is not a lifecycle value")
    if not fields.get("Owner"):
        problems.append("Owner is missing or empty")
    if not fields.get("Summary"):
        problems.append("Summary is missing or empty")
    effort = fields.get("Effort", "")
    if effort and effort not in EFFORTS:
        problems.append(f"Effort {effort!r} is not S/M/L/XL")
    intel = fields.get("Intelligence", "")
    if intel and intel not in INTELLIGENCE:
        problems.append(f"Intelligence {intel!r} is not High/Medium/Low")
    if status in ("Blocked on Human", "Waiting") and not fields.get("Blocked reason"):
        problems.append(f"{status} card has no Blocked reason")
    if status in ("Blocked on Human", "Human to do"):
        check_agenda(fields, problems, warnings if warnings is not None else [])
    return problems


def attention(fields, today):
    if fields.get("Status") == "Done":
        return []
    flags = ["Watch issue"] if fields.get("Watch issue") else []
    # A date can prompt a review. Only the log establishes 24h without progress.
    if fields.get("Status") == "In progress":
        last = fields.get("Last update") or fields.get("Claimed at", "")[:10]
        if last != today.isoformat():
            flags.append("Check progress")
    deferred = None
    for key in ("Deferred until", "Do by"):
        raw = fields.get(key)
        if not raw:
            continue
        try:
            when = card_date(raw)
        except ValueError:
            flags.append("Check " + key)
            continue
        if key == "Deferred until":
            deferred = when
            if when <= today:
                flags.append("Deferral ended")
        elif deferred and deferred > today and deferred > when:
            flags.append("Deferred past due date " + raw)
        elif when <= today + timedelta(days=1):
            flags.append("Due " + raw)
    return flags


def changes(folder, since):
    def git(*args, allow_empty=False):
        result = subprocess.run(["git", *args], cwd=folder, stdout=subprocess.PIPE)
        if not (allow_empty and result.returncode == 1):
            result.check_returncode()
        return result.stdout

    def snapshot():
        head = git("rev-parse", "--verify", "HEAD").decode().strip()
        if git("--no-optional-locks", "status", "--porcelain", "--untracked-files=all", "--", "*.md"):
            raise ValueError("sync outstanding card edits before reading changes")
        return head

    head = snapshot()
    if since:
        if not re.fullmatch("[a-f0-9]{%d}" % len(head), since):
            raise ValueError("use the full saved commit or start again without a cursor")
        git("merge-base", "--is-ancestor", since, head)
        paths = git("diff", "--no-renames", "--relative", "--name-status", "-z", since, head, "--", "*.md")
        parts = os.fsdecode(paths).split("\0")
        edits = dict(zip(parts[1::2], parts[::2]))
    else:
        paths = git("ls-files", "-z", "--", "*.md")
        edits = dict.fromkeys(os.fsdecode(paths).split("\0")[:-1], "Initial")
    # Git selects candidates. No card bodies or private receipts enter the feed.
    pattern = (r"""^["']?((Do by|Deferred until)["']?:[[:space:]]*[^[:space:]]"""
               r"""|Watch issue["']?:|Status["']?:.*In progress)""")
    timed = git("grep", "-I", "-z", "-l", "-E", pattern, "--", "*.md", allow_empty=True)
    items = []
    today = date.today()
    for name in sorted(set(edits).union(os.fsdecode(timed).split("\0")[:-1])):
        path = folder / name
        if path.name in SKIP:
            continue
        if edits.get(name) == "D":
            items.append([name, "Removed"])
            continue
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"expected a regular card at {name!r}")
        fields = parse_frontmatter(path.read_text(encoding="utf-8")) or {}
        flags = attention(fields, today)
        if flags or name in edits:
            if since and name in edits:
                flags.insert(0, "New" if edits[name] == "A" else "Changed")
            items.append([name, fields.get("Owner", ""), fields.get("Status", ""), *flags])
    if snapshot() != head:
        raise ValueError("board changed during the read")
    return {"cursor": head, "items": items}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=Path("meta/tasks"))
    parser.add_argument("--changes", metavar="COMMIT", nargs="?", const="",
                        help="read a synced Git board since the last processed commit")
    args = parser.parse_args()
    folder = args.folder
    if args.changes is not None:
        try:
            print(json.dumps(changes(folder, args.changes)))
        except (ValueError, OSError, subprocess.CalledProcessError) as exc:
            sys.exit(f"Cannot read changes ({exc}). Keep the old cursor and reconcile the board.")
        return 0
    failed = 0
    checked = 0
    for card in sorted(folder.rglob("*.md")):
        if card.name in SKIP:
            continue
        checked += 1
        warnings = []
        problems = lint(card, warnings)
        if problems or warnings:
            print(f"{card.relative_to(folder)}:")
            for p in problems:
                print(f"  - {p}")
            for warning in warnings:
                print(f"  - Warning: {warning}")
        if problems:
            failed += 1
    noun = "card" if checked == 1 else "cards"
    print(f"\n{checked} {noun} checked, {failed} failing")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
