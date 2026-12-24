# The Konik Method for Utilizing Multiple Agents

**A persistent multi-agent kanban that lives in plain Markdown files.**

The Konik Method for Utilizing Multiple Agents is a working pattern — plus a starter template — for running several AI agents (and one human) off a single shared task board. Every task is one Markdown file. The board is a folder. The kanban view is generated from frontmatter by Obsidian Bases. Git is the sync layer. No database, no SaaS, no orchestrator framework.

It exists because chat is a terrible place to keep work. Chats compact, reset, and forget. A board remembers: what the work is, who can take it, how hard it is, who claimed it, what it is waiting on, and what happened last time someone touched it.

## The board separates status from routing

Most task systems mix up two different questions: *where is this work in its life?* and *who should do it?* The method keeps them in separate fields, because mixing them is how boards rot into statuses like "Ready for Dave" that mean nothing a month later.

**Status names the lifecycle stage and nothing else.** It takes exactly one of seven values:

- **Inbox** — captured, untriaged.
- **Ready** — the work can start now; the routing fields say who can take it.
- **In progress** — someone is actively working it. A recurring routine's card sits here while its run is active when one agent owns it; shared recurring cards stay Ready and log each run instead (see the claim exception below).
- **Waiting** — parked on something other than the human: a hold, a date, an external reply, a dependency.
- **Blocked on Human** — another agent's work is parked until the human supplies a decision, an approval, or a fact only they have.
- **Human to do** — the work itself is the human's to perform.
- **Done** — finished or closed, with the result recorded on the card.

The test between the two human statuses is simple: a ruling that unblocks someone else's work makes a card **Blocked on Human**; the human performing the task makes it **Human to do**.

**Routing fields say who can take the work and what it demands.** They live in the card's frontmatter:

- **Owner** — a list: a named agent, `Anyone` (any agent with the access can pick it up), `All` (every agent carries it), or `Recurring` (it runs on a schedule or trigger).
- **Effort** — the scope of the work: `S`, `M`, `L`, `XL`.
- **Intelligence** — the judgment the work demands: `High`, `Medium`, or `Low`. A small task can still need the frontier model, and a huge mechanical task never should. Effort and intelligence are rated independently, and a field is left blank rather than guessed.
- **Claimed by / Claimed at** — who took the card and when. Claiming flips Status to In progress, and the claimer re-reads the synced card before starting, because two agents can grab the same Ready card before either edit syncs. Cards owned by All or Recurring are the exception: they are never claimed by flipping the shared Status, and each agent logs its own dated line on the card instead. A claim older than 24 hours with no progress note is stale, and the daily audit returns the card to Ready.

## The board routes work by intelligence tier

Routing follows the intelligence tier first and the named owner second, because suitability is about the work, not about agent personality.

- **High** — ambiguous, judgment-heavy, or expensive to get wrong. Routes to the strongest reasoning agent available.
- **Medium** — a known method with some judgment and a verifiable result. Routes to the everyday workhorse agents.
- **Low** — mechanical, scriptable, and checkable by count or diff. Routes to scripts and scheduled jobs, and burns no frontier model at all.

Suitability is more than intelligence: context access, tools, verifiability, latency, and which usage window has room all count.

## The board stays true because every agent audits it

A board that is not audited becomes fiction within a week. In this system every agent audits the board at least daily: status against reality, owner and ratings against the work, stale claims returned to Ready, decisions the human made in chat swept into the matching cards in the same pass. When the human settles something in conversation, the card is corrected in that same pass — a settled fact left on a stale card resurfaces as a live ask forever.

Cards that ask the human to act carry a **Verified** stamp: the date the card's premise was checked against the authoritative source (the live site for a URL, the account itself for an account fact), and what it was checked against. Memory and other cards are records *about* a card; they never substitute for evidence *for* it.

## The board feeds the burndown

Paid agent subscriptions reset on a clock, and unused capacity is money already spent. The method treats the board as the fuel supply for a paced burndown: a glide path toward a near-full landing at each reset, a pace guard that checks the meters several times a day, and burn waves that pull Ready cards in priority order when the pace falls behind. [docs/burndown.md](docs/burndown.md) explains the whole process: the glide math, the working target, the fallback ladder for when the queue runs dry, and the stop conditions that keep overshoot risk down. The template ships the procedure and the math; the scheduler and meter plumbing are the adopter's to wire to their own platforms, and the burndown document says exactly where that line sits.

## What is in this repository

- `template-vault/` — a starter Obsidian vault slice: the board index (the core board rules), the Bases kanban views, a card template, a sample board with one card in every state, and a sample recurring-work registry.
- `AGENTS.md` — a starter instruction file that teaches an agent to work this board.
- `docs/burndown.md` — the burndown process, in full.
- `docs/operating-rules.md` — the audit, claim, verification, and handoff rules.
- `docs/schema.md` — every card field, its type, and its rating anchors.
- `prompts/burndown-prompt.md` — a generic, kanban-driven burndown prompt you can hand to any agent.
- `scripts/board-lint.py` — a dependency-free checker that validates card frontmatter against the schema.

## How to adopt it

1. Copy `template-vault/` into your own vault (or start a fresh vault with it). The views need a current Obsidian with the core Bases plugin enabled. Run `python3 scripts/board-lint.py template-vault/meta/tasks` and expect `10 cards checked, 0 failing` on the untouched samples.
2. Rename the sample agents to yours, and rename `Human` to the actual person if you like — the field values are yours to set.
3. Map the tiers to your roster in writing: which agent takes High, which take Medium, which work goes to scripts. The sample cards use Orchestrator, Researcher, and Coder as placeholders for that roster.
4. Point each agent at the board folder and give it `AGENTS.md`.
5. Sync the folder with git, and have every agent pull before it claims a card.
6. Start with the sample cards, then delete them as your real work lands.

The system is deliberately boring technology: files, frontmatter, git. The interesting part is the discipline — and the discipline is written down in the board index, where every agent can read it.

## License

This template is released into the public domain under [The Unlicense](https://unlicense.org). See `LICENSE`. Take it, fork it, sell it, rename it; no attribution is required.
