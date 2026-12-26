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
"""
import re
import sys
from datetime import date
from pathlib import Path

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
        elif line.lstrip().startswith("- ") and current == "Owner":
            fields[current] = (fields[current] + " " + line.lstrip()[2:].strip()).strip()
    return fields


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
            day = date.fromisoformat(raw)
            if day.isoformat() != raw:
                raise ValueError
        except ValueError:
            problems.append(f"{key} needs a date in YYYY-MM-DD format")
        else:
            dates[key] = day
            if key == "Verified" and day > date.today():
                problems.append("Verified cannot be in the future")
    verified, deferred = dates.get("Verified"), dates.get("Deferred until")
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


def main():
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "meta/tasks")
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
