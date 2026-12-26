---
Status: Ready
Owner:
- All
- Recurring
Priority: P1 Now
Area: Operations
Summary: List the board's recurring routines, who runs each one and which can run during a burndown.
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

If one agent coordinates the others, name it here with the jobs and allowances it manages. Standalone waves skip those. List the board writer, job and alert owner for each routine and one spending plan per allowance. If there's a backup, record when the daily audit is due, what the backup checks if it's missed and any fallback batch already reserved with its worker, limit and expiry. Keep personal permissions in each agent's own account.

## Registered routines (sample)

- **Audit the board every day** — Owner All + Recurring — burndown-eligible for work outside the prime's list. See the audit card.
- **Pace guard checks** — Owner Orchestrator + Recurring — fixed-time.

## Reset days (sample placeholders)

- Orchestrator's platform: resets [weekday].
- Researcher's platform: resets [weekday].
- Coder's platform: resets [weekday]. Whoever adds, moves, or kills a routine updates this registry in the same pass. A routine that lives only in one agent's scheduler is unregistered, and unregistered work is invisible to every other agent's burndown.
