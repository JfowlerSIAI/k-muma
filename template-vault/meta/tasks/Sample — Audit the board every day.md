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
- For each watch, compare the last successful source check and last report with the expected check and grace period. Follow the failure plan for a missed or failed check. Log any gap even if the audit itself succeeded. Keep independent alerts running.
- Status matches reality.
- Owner, Priority, Summary, Effort, and Intelligence match the work.
- Check claims with no progress in 24 hours. For jobs under a prime or anything that could cause harm if repeated, check for completed or pending actions at the source and confirm the worker stopped. Record the outcome. Move unfinished work back to Ready only when it's safe to retry. If uncertain, use Waiting with a Blocked reason. For All or Recurring cards hold just the affected action in the log.
- Blocked reason names a real blocker and a real holder.
- Links, commits, and live pages the card cites still check out.
- Decisions the human made in chat are swept into their cards the same day.

## Log

The prime logs one daily audit for the jobs listed under it in the registry. If that entry is missing at the agreed time, the named backup checks its assigned list once and logs the result. Check for an existing entry before starting. Other agents audit only the remaining work and log their own checks. The log is the completion record; the shared Status never flips for one agent's audit.
