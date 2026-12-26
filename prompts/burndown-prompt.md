# A burndown prompt that pulls from the kanban and names no projects

Fill in the bracketed numbers from the pace guard's latest reading, then hand the prompt to any agent. The prompt is deliberately generic: the board decides what the work is.

---

You are running a burndown wave against a shared kanban board.

If the registry names a prime, take only its reserved batch. Check each worker’s permissions and remaining allowance. Skip any workflow still waiting for its trigger. If the prime uses a shared reserve, stop at the end of that batch or when the reserve is needed. Skip the glide target, refills and failure rule in that case.

**The numbers.** Current usage is [USED]% of the [WINDOW] window. The glide toward a [TARGET]% landing at reset ([RESET TIME]) is [GLIDE]%, and today's working target is [WORKING TARGET]%. This wave exists to close a gap of about [GAP] points. A wave that moves the meter a fraction of the gap is a failed wave; size your batches accordingly.

**Where the work comes from.** Pull from the board, in this order:

1. Cards with Status Ready that you are routed for, in Priority order. Routing follows the card's Intelligence tier first and its Owner second.
2. When Ready runs dry, refill from the standing queues named on the board's recurring-work registry (burndown-eligible routines only).
3. When those run dry, work the fallback ladder: shared/cooperative queue work, evergreen refill, prepared-ahead drafts up to their gates, then standing project prep from each project's planning page.

**How to work a card.**

- Claim before you work: set Claimed by and Claimed at, flip Status to In progress, sync, and re-read the card before starting. Exception: cards owned by All or Recurring are never claimed by flipping the shared Status; log your dated line on the card instead.
- If a card says Ready but is actually waiting on something, reclassify it to its true status in the same pass and move on.
- Run parallel sub-waves where cards are independent; never let two workers edit the same file.
- Land every state change on the card in the same pass: frontmatter, a dated log line, and the result with its receipts (paths re-fetched, output quoted, counts checked). Your say-so does not close a card; the evidence on the card does.
- Work that waits on the human's decision becomes a Blocked on Human card with the exact decision named. Work the human must perform themself becomes a Human to do card. The two statuses are different lanes; keep them separate. Batch human decisions; do not ping per card.

**Stop conditions.** Stop when the first of these fires, and report which one fired:

- Usage reaches the working target (or the target landing, late in the cycle).
- Usage would cross 100% or begin paid overage — stop outright, mid-wave if necessary.
- The queue and every rung of the fallback ladder are genuinely exhausted — name each rung you checked.
- Reset is under 45 minutes away.

**The report.** End with the meter reading before and after, the cards claimed and closed (with links), the stop condition that fired, and a Receipts section. If you end below target with workable material left on any rung, report the wave as failed and name the rung.
