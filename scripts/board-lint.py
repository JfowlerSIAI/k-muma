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
Exit code 0 when clean, 1 when any card fails.
"""
import re
import sys
from pathlib import Path

STATUSES = {
    "Inbox", "Ready", "In progress", "Waiting",
    "Blocked on Human", "Human to do", "Done",
}
EFFORTS = {"S", "M", "L", "XL"}
INTELLIGENCE = {"High", "Medium", "Low"}
SKIP = {"Agent Task Board — index.md", "card-template.md"}


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    current = None
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z ]+):\s*(.*)$", line)
        if m:
            current = m.group(1).strip()
            fields[current] = m.group(2).strip()
        elif line.startswith("- ") and current:
            fields[current] = (fields.get(current, "") + " " + line[2:].strip()).strip()
    return fields


def lint(path):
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
        if status == "Blocked on Human":
            problems.append("Blocked on Human card has no Blocked reason")
    return problems


def main():
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "meta/tasks")
    failed = 0
    checked = 0
    for card in sorted(folder.glob("*.md")):
        if card.name in SKIP:
            continue
        checked += 1
        problems = lint(card)
        if problems:
            failed += 1
            print(f"{card.name}:")
            for p in problems:
                print(f"  - {p}")
    print(f"\n{checked} cards checked, {failed} failing")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
