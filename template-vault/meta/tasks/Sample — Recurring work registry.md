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

For each job, one assistant can handle everything. When duties differ, name them here. The outcome owner follows up until the job is settled. The executor does the work. The usual alert owner batches updates. An urgent exception goes straight from the source. Whoever sends a notice records when it went out.

| Job | Outcome | Executor | Usual alert | Urgent exception |
|---|---|---|---|---|
| F1 v1, check fares | Planner | Researcher | Planner | Researcher alerts directly if an agreed fare expires before the brief. |

For each watch, record the schedule, time zone, acceptable delay and response to a missed or failed check. Keep the current check times with the routine. A quiet success needs no board edit.

| Watch | Expected | Grace | If the check fails or no report arrives |
|---|---|---|---|
| F1 v1 | Daily at 09:00 and 15:00 UTC | 30 min | Researcher retries once. Planner flags a continuing gap once. Keep airline alerts on. |

If a prime coordinates work, name it, the board writer, the jobs and one plan for each allowance it manages. Standalone waves skip those. Record the daily audit time, any backup's list and any reserved fallback batch with its worker, limit and expiry. Keep private permissions in each app.

## Registered routines (sample)

- **Audit the board every day** — Owner All + Recurring — burndown-eligible for work outside the prime's list. See the audit card.
- **Pace guard checks** — Owner Orchestrator + Recurring — fixed-time.

## Reset days (sample placeholders)

- Orchestrator's platform: resets [weekday].
- Researcher's platform: resets [weekday].
- Coder's platform: resets [weekday]. Whoever adds, moves, or kills a routine updates this registry in the same pass. A routine that lives only in one agent's scheduler is unregistered, and unregistered work is invisible to every other agent's burndown.
