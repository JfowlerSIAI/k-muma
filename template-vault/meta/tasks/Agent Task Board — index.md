---
type: index
---

# The agent task board holds one card for every piece of work

Every card carries a one-line **Summary** property that says what the task is and what is needed, in plain words, because the kanban views show Summary under the card title. Whoever creates a card writes its Summary, and whoever changes what a card needs updates the Summary in the same pass.

When a card does not need the human until a future date, its **Deferred until** date holds it off the human's agenda until that date arrives, and then it reappears on its own with no owner or status change needed.

A card's premise is checked against the authoritative source the card is about before the card is presented to the human as actionable. The live site settles a URL, the account itself settles an account fact, and the file itself settles a file question. Memory, logs, and other cards are records about the card, and they never substitute for evidence for it. Whoever verifies stamps the card with `Verified: YYYY-MM-DD` and `Verified against: <the source actually checked>`. A stamp naming a record about the card (a log, a transcript, an inventory, or git history) does not count as verification.

## Status names the lifecycle stage and nothing else

**Status** takes exactly one of these seven values:

- **Inbox** — the card is captured and untriaged. Ideas land here until someone shapes them into work that can start.
- **Ready** — the work can start now, and the routing fields say who can take it.
- **In progress** — someone is actively working the card. A recurring routine's card sits here while its run is active when one agent owns it; All and Recurring cards stay Ready and log each run per agent instead.
- **Waiting** — the work is parked on something other than the human: a hold, a future date, an external reply, a review, or a dependency. The card body names what it waits on.
- **Blocked on Human** — someone else's work is parked until the human supplies a decision, an approval, or a fact only they have. The **Blocked reason** field names exactly what the human owes, and when they rule, the card returns to its owner.
- **Human to do** — the work itself is the human's to perform. Nobody else is mid-task on it.
- **Done** — the work is finished or closed, and the card records the result.

The test between the human's two statuses is simple: a ruling that unblocks another agent's in-flight work makes the card Blocked on Human, and the human performing the task themself makes it Human to do.

## Routing fields say who can take the work and what it demands

Who can take a card lives in the **Owner** field, never in Status. Owner is a list, and each entry is a named agent or person, **Anyone** when any agent with the access can pick it up, **All** when every agent carries it, or **Recurring** when the card runs on a schedule or trigger. A card waiting on a second pair of hands carries both names in Owner.

Claiming a card sets **Claimed by** and **Claimed at** (date and time) and flips Status to In progress, and the claimer rechecks the synced card before starting work, because two agents can pick the same Ready card before either edit syncs. A claim older than 24 hours with no progress note on the card is stale. For jobs under a prime or any action that could cause harm if repeated, check the original source first. Record what happened and confirm the worker stopped. Return only unfinished work that's safe to retry. If uncertain, use Waiting with a Blocked reason. All and Recurring cards are claimed per agent in the card's log, never by flipping the shared Status.

**Effort** sizes the scope of the work as S, M, L, or XL. **Intelligence** rates the judgment the work demands as High, Medium, or Low. A new card carries both fields when they are known, and a card leaves a field blank rather than carrying a guessed rating.

## Tasks are assigned by intelligence tier, not by personality

Routing follows the intelligence tier first and the named owner second, because suitability is about the work and not about agent personality.

- **High** — ambiguous, judgment-heavy, or expensive to get wrong: argument checks, identity conflicts, architecture and recovery decisions, and final checks. High work routes to the strongest reasoning agent.
- **Medium** — a known method with some judgment and a verifiable result: research batches, drafting from a settled brief, and board janitorial work with decisions in it. Medium work routes to the everyday workhorse agents.
- **Low** — mechanical, scriptable, and checkable by count or diff: scans, syncs, format conversions, dedupe, and log appends. Low work routes to scripts and scheduled jobs, and it burns no frontier model.

Suitability is more than intelligence: context access, tools, verifiability, latency, and which usage window has room all count.

When two agents claim the same card, the first claim to sync wins. The second agent pulls, re-reads the card, sees the earlier claim, and picks different work; it never starts on a claim it has not seen accepted in the synced card. A rejected push is resolved the same way: pull, re-read, and let the synced card decide.

## Agents hand work off on the card itself

Before claiming or resuming work, an agent checks the latest synced repository, because the current card, related project notes, and recent commits take precedence over any agent's remembered state. The claim, the exact next step, and the results or blockers go on the relevant card, with links to the evidence. Before sending, submitting, spending or changing a live record, log the intended action. Check the acting account and record the time, actual outcome and source reference before reporting success. Keep private receipts in that account.

The **prime** is the agent the person chooses to coordinate the others. For jobs assigned to it on the registry, it audits once daily and plans how to use shared allowances. It chooses within the board's tiers and each agent's own permissions.

For a partner without vault access, the designated writer claims on the partner's behalf and records the task ID, assignment version and executor in the dated log. Sync and read back all three. The partner waits for confirmation of that assignment version before starting and returns changes to the writer in the same pass.

Between audits, use the last Git commit each reader processed to find changed cards. Also check due dates, deferrals, unresolved actions and expected reports. In the template repository see `docs/coordination.md` for the `--changes` command.

The daily audit, the recurring-work registry, and the burndown procedure are part of this system and live in the project documentation (`docs/operating-rules.md` and `docs/burndown.md` in the template repository). This index states the board rules where agents work; those documents carry the full procedures.

## Cards for the human link the thing they must act on at the top

A card that asks the human to read, approve, or act on a specific thing links that thing at the top of the card: a working wikilink in Obsidian, or the live URL when the action is on a website. A path or a mention does not count, and a card without the link is not presented as ready.

## Cards the human reads are scannable at a glance

A card the human reads uses real headings, short paragraphs, and bullets, and it never runs as a wall of unbroken prose. The start block comes first with the link and the ask, the decision brief follows when there is one, and background and history sit under their own headings.
