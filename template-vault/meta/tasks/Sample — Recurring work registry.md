---
Status: Ready
Owner:
- All
- Recurring
Priority: P1 Now
Area: Operations
Summary: Every agent's recurring routines live on this one card, so any agent can pick up another agent's routine during a burndown.
Effort: S
Intelligence: Low
Last update: 2026-01-05
---

# Recurring work registry

Every recurring routine is registered here, split into two kinds:

- **Burndown-eligible** — audits, sweeps, watches, and passes that can run whenever an agent has spare capacity.
- **Fixed-time** — routines tied to the human's calendar, connectors, or chat, which run at their set times and no other.

Each agent lists its routines, its subscription reset day, and which kind each routine is.

## Coordination (optional)

If one agent coordinates the others, name it here. List the board writer, job and alert owner for each routine, shared allowances and any backup for urgent work. Keep personal permissions in each agent's own account.

## Registered routines (sample)

- **Audit the board every day** — Owner All + Recurring — burndown-eligible. See the audit card.
- **Pace guard checks** — Owner Orchestrator + Recurring — fixed-time.

## Reset days (sample placeholders)

- Orchestrator's platform: resets [weekday].
- Researcher's platform: resets [weekday].
- Coder's platform: resets [weekday]. Whoever adds, moves, or kills a routine updates this registry in the same pass. A routine that lives only in one agent's scheduler is unregistered, and unregistered work is invisible to every other agent's burndown.
