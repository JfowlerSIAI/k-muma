---
Status: Ready
Owner:
- All
- Recurring
Priority: P1 Now
Area: Operations
Summary: Check daily for stale claims, wrong statuses and decisions that never reached their cards. The prime does this when designated.
Effort: M
Intelligence: Medium
Last update: 2026-01-05
---

# Audit the board every day

## The audit checks every open card

- Review **Needs verification** in AGENDA and run the board linter. Check flagged dates and sources before asking the human to act.
- Status matches reality.
- Owner, Priority, Summary, Effort, and Intelligence match the work.
- Claims older than 24 hours with no progress note return to Ready. For jobs coordinated by the prime, check the source and record completed work. Return unfinished work to Ready only if the worker stopped and a retry is safe. Otherwise use Waiting with a Blocked reason.
- Blocked reason names a real blocker and a real holder.
- Links, commits, and live pages the card cites still check out.
- Decisions the human made in chat are swept into their cards the same day.

## Log

The prime logs one daily audit for the jobs listed under it in the registry. If that entry is missing at the agreed time, the named backup checks its assigned list once and logs the result. Check for an existing entry before starting. Other agents audit only the remaining work and log their own checks. The log is the completion record; the shared Status never flips for one agent's audit.
