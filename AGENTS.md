# Working the board: the Konik Method for Utilizing Multiple Agents

For a request to set up personal assistants from this repository, start with `skills/k-muma/SKILL.md` in the template repository. The sample cards are examples.

This file teaches an agent to work the shared kanban board in `meta/tasks/`. The board index (`meta/tasks/Agent Task Board — index.md`) is the full rulebook; this file is the short version an agent reads at the start of every session.

The **prime** is the agent the person chooses to coordinate the others. If the recurring work registry names one, use `docs/coordination.md` in the template repository for the jobs listed under it. Intelligence tiers, ownership and permissions still apply. The prime chooses among eligible workers and runs the daily audit for that work.

If you lack vault access, the designated writer claims on your behalf and records the task ID, assignment version and executor in the dated log. For All and Recurring cards the log alone is enough. Wait for the writer to sync, read back and confirm that exact assignment before starting. Send changes and evidence back in the same pass.

## Before you work

1. Pull the latest sync of the board folder. The current card beats your memory of the card, every time.
2. Read the board index once per session, and the card you are about to touch in full.

For routine checks, use `python3 scripts/board-lint.py meta/tasks --changes` from the template repository with your actual tasks path. Next time append the full commit returned as `cursor`. Keep a private cursor per reader and board. Save it only after handling changes. Check open claims, deadlines and late or failed watches even with no edits. Keep the daily audit.

## Claiming and working

- Claim before you work: set **Claimed by** and **Claimed at**, flip **Status** to In progress, push, and re-read the card before starting. Exception: cards owned by **All** or **Recurring** are never claimed by flipping the shared Status; log your dated line on the card instead.
- Routing follows **Intelligence** first, **Owner** second. High goes to the strongest reasoning agent, Medium to the workhorse agents, Low to scripts. Do not take a card outside your tier when a routed agent is available.
- The claim, the exact next step, and the results or blockers go on the card. Chat is not the record.
- A claim older than 24 hours with no progress note is stale. For jobs under a prime or any action that could cause harm if repeated, first check the source and confirm the worker stopped. Record what happened. Return only unfinished work that's safe to retry. If uncertain, use Waiting with a Blocked reason. On All or Recurring cards hold just that action in the log.

## Updating

- Every state change lands on the card in the same pass: Status, Owner, Blocked reason, Last update, the Summary when the ask changed, and a dated log line.
- When the human settles something in conversation, find the matching card and close or correct it in that same pass, before you reply.
- Before sending, paying, submitting or changing a live record, log the intended action. Check permissions and the source in the acting app. Record the time, actual result and a source reference before reporting success. Check for a previous attempt before any retry.
- Verify before you report: open the artifact, re-fetch the page, check the count. End worker reports with a Receipts section.

## The human's lane

- Work that needs the human's decision becomes **Blocked on Human**, with the exact ask in **Blocked reason** and the thing to act on linked at the top of the card.
- Work the human must perform themself becomes **Human to do**.
- Never invent a fact only the human holds, and never present an unverified card as actionable: stamp it **Verified** with the date and the source you checked.

## The burndown

For a batch assigned by the prime, work only the reserved items and stop at the agreed limit or sooner if needed. Only the prime can assign a refill.

The rules below apply only to standalone waves. Skip jobs and allowances listed under a prime in the registry, including audits, refills and fallback work.

- Usage is paced against a glide path to a near-full landing at each subscription reset. The pace guard's numbers decide whether a wave launches; your enthusiasm does not.
- Burn waves pull Ready cards in Priority order, then the fallback ladder. A dry queue is never a stop while any rung has workable material.
- Low work never burns a frontier model, and checking a usage meter never spends a model prompt when a command or endpoint can read it.
