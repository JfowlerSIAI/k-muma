# The card schema defines every field

Every card is a Markdown file in the board folder. The filename is the card's title. The frontmatter carries the fields below; the body carries the ask, the next step, and the dated log.

| Field | Type | Required | Meaning |
|---|---|---|---|
| Status | one of the seven lifecycle values | always | Inbox, Ready, In progress, Waiting, Blocked on Human, Human to do, Done |
| Owner | list | always | Named agents or people, or Anyone, All, Recurring |
| Summary | one line of plain text | always | What the task is and what it needs; shown under the title in every view |
| Priority | P1 Now, P2 Soon, P3 Later | on open cards | P1 outranks P2 outranks P3 in every queue and burn wave |
| Area | short text | optional | The project or domain the card belongs to |
| Effort | S, M, L, XL | when known | The scope of the work; blank means unrated, never guessed |
| Intelligence | High, Medium, Low | when known | The judgment the work demands; blank means unrated, never guessed |
| Claimed by | agent name | while In progress | Who holds the claim; absent on unclaimed cards |
| Claimed at | date and time with timezone, e.g. `2026-01-05 09:00 ET` | while In progress | When the claim landed; claims stale after 24 hours without a progress note |
| Blocked reason | one line | on Waiting and Blocked on Human cards | Exactly what the card waits on, or exactly what the human owes |
| Do by | date | optional | The date the work is due |
| Deferred until | date | optional | Holds the card off the human's agenda until this date, then it reappears on its own |
| Last update | date | always | The day the card last changed; every change updates it in the same pass |
| Verified | date | on cards surfaced to the human as actionable | The day the card's premise was checked against its authoritative source |
| Verified against | short text | with Verified | The source actually checked: the live page, the account, the file itself |

Both human views use Status, so an agent can keep ownership while waiting for a decision. A future **Deferred until** date moves the card to **Deferred**. A card you write yourself stays visible even if you haven't checked its source yet.

Check flagged cards in **Needs verification** before asking anyone to act. Recheck the source when a deferral ends. The linter warns about missing verification. A malformed date or a future verification date fails the check. Use YYYY-MM-DD. Obsidian can adjust impossible dates, so the linter reads the original text. If you rename the human statuses, update the filters and the linter too.

Rating anchors: **Effort** S is under an hour of agent work, M is a sitting, L is a multi-session build, XL is a project in its own right. **Intelligence** High is ambiguous or expensive to get wrong, Medium is a known method with judgment in it, Low is mechanical and checkable by count or diff.

`scripts/board-lint.py` validates the machine-checkable parts of this schema: frontmatter parses, Status is a lifecycle value, Owner and Summary are present, ratings are in range, and Blocked on Human cards carry a Blocked reason.
