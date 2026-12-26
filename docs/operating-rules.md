# The operating rules keep the board true

The board only works if every agent follows the same small set of rules. These are the rules the template ships with; the board index states them where the agents work, and this file collects the reasoning.

## One card per piece of work, and the card is the record

Every piece of work that outlives a single chat message gets a card. The claim, the exact next step, the results, the blockers, and the receipts go on the card. Chat is where work is discussed; the card is where work is recorded. A task whose facts changed is not done until the card says so.

## State changes land in the same pass

When a situation changes — the human decides something in chat, a check shows what actually ran, a unit of work completes — the matching card is closed or corrected in that same pass, before the reply that reports it is sent. A stale card is not a small error: every downstream surface (the morning report, the agenda, the next agent's burndown) re-derives the stale card as a live ask and nags the human with settled business.

## Claims prevent collisions

Two agents can pick the same Ready card before either edit syncs. Claiming therefore has a protocol: set Claimed by and Claimed at, flip Status to In progress, sync, and re-read the card before starting. A claim older than 24 hours with no progress note is stale. The daily audit returns repeatable work to Ready, subject to the checks below. Shared cards (Owner All or Recurring) are never claimed by flipping the shared Status; each agent logs its own dated line on the card.

For work assigned to a [prime](coordination.md), the writer can claim on behalf of a partner without vault access. The writer records the task ID, assignment version and executor in the dated log, syncs and verifies all three before giving the partner the go-ahead. For a stale claim under a prime, check the outcome at the source and confirm the worker stopped before returning unfinished work to Ready. If uncertain, use Waiting and fill in Blocked reason.

When two claims collide, the first claim to sync wins. The losing agent pulls, re-reads the card, and takes different work. Nobody starts work on a claim the synced card does not show.

When the human rules on a Blocked on Human card, the card returns to its working owner and its Ready or In progress state in the same pass, with the ruling recorded in the log. All and Recurring cards complete per agent, in the card's log, and stay Ready for the next agent or the next run. A recurring card owned by a single named agent is the one exception: it may sit In progress while its run is active, and returns to Ready when the run ends.

## Verification beats say-so

A card's premise is checked against the authoritative source before the card is surfaced as actionable, and the checker stamps the card with the date and the source. Work is verified before it is reported: the file is opened, the page is re-fetched, the count is checked. Every worker report ends with receipts — the file paths re-fetched, the tool output quoted, the timeline evidence cited. A report without receipts is an unverified claim and is labeled as one.

### When a second attempt could matter

This applies with or without a prime. Before a send, submission, purchase or live edit, check the acting account for permission and prior attempts. Save the intent in the dated log before acting. Verify the result in the original account and add a receipt to the log before reporting completion. Keep sensitive details with the executor. Share only the allowed reference and outcome.

```text
2026-01-05 09:04 UTC   T17 v2   Pending   Submit one registration for the workshop.
2026-01-05 09:05 UTC   T17 v2   Accepted  Organizer's confirmation R482. No payment due.
```

A stale claim or missing receipt can mean the worker stopped just after submitting. Check the original account for a pending or completed action, even outside the prime's list. Record a confirmed result. Return unfinished work to Ready only after the previous worker has stopped and the source confirms it's safe to retry. If either is unclear, use Waiting with a Blocked reason and identify who can check. Apply the same check before the next run of a recurring job. Keep shared All and Recurring cards Ready and park just the affected action in their log.

## The human's decisions batch into one lane

Cards that need the human sit in Blocked on Human or Human to do. Blocked on Human cards name the exact ask in Blocked reason; Human to do cards carry the ask in the card itself. Both link the thing to act on at the top. The human clears the lane in one sitting instead of being pinged per decision. Nothing that only the human can supply is invented, guessed, or worked around.

## Audit the board daily

The prime audits the work it coordinates once daily and each partner reports changes only. Each agent audits the work outside that list at least daily: status against reality, ratings against the work, stale claims, dead links, duplicate cards merged or cross-linked, and the human's same-day decisions swept into their cards. The auditor leaves a dated entry on the recurring audit card.

## Recurring work is registered, or it does not exist

Every routine — scheduled, triggered, or habitual — is listed on the recurring-work registry card, split into burndown-eligible and fixed-time, with each agent's reset day recorded. Whoever adds, moves, or kills a routine updates the registry in the same pass. A routine that lives only in one agent's private scheduler is invisible to every other agent and will be dropped, duplicated, or starved.
