# Using a prime with your board

Your prime is the assistant you choose to coordinate the others. Give it [the setup link](../skills/k-muma/SKILL.md) and mention your board. You decide which jobs, if any, it coordinates.

## Keeping the instructions

If your assistant can save the arrangement in its own instructions or routine, that's enough. You can also install the [skill folder](../skills/k-muma) to keep the setup and reference files together.

<details>
<summary>Make an upload for Claude or Gemini</summary>

From the repository root, use the command for your app. [Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) takes a folder inside the ZIP. [Gemini](https://support.google.com/gemini/answer/17094296?hl=en) takes the skill file at the top level.

```sh
git archive --format=zip --prefix=k-muma/ -o k-muma-claude.zip HEAD:skills/k-muma
git archive --format=zip -o k-muma-gemini.zip HEAD:skills/k-muma
```

</details>

## When the prime runs the board

List the prime, its jobs and one spending plan per allowance on the existing registry. It handles the daily audit and human agenda for that work. Confirm replacement schedules before retiring duplicates or switching off an old pace guard. Replace All on the audit card only if the prime covers the whole board. Otherwise the other agents audit just the remaining cards. Standalone waves skip all jobs and allowances listed under the prime.

For coverage during an outage, the prime can reserve a small batch from the fallback ladder in advance. Name the worker, tasks, limit and expiry. Count it against the allowance at once. That worker can use the batch if the prime misses its audit. Other workers still skip it.

One agent with vault access records each coordinated outcome. It can be the prime or a designated board writer. Record only work that belongs on this board. Keep personal instructions, tests and messages out of the cards. If no writer is available, keep board assignments with their current owners. Hold new handoffs.

**Before a partner starts**, the writer records the executor in Claimed by, adds Claimed at and sets In progress. Put the task ID, assignment version and executor in the dated log, for example `2026-01-05 T17 v1 Gemini claimed the train check`. For All or Recurring work use the log alone. Sync, read back the latest claim and confirm all three with the partner. Repeat for a changed assignment. The partner waits for that confirmation and sends changes and evidence straight back to the writer. If the writer goes offline, keep results until it can reconcile them.

For a coordinated claim with no progress in 24 hours, confirm the executor stopped and check the source. Record completed actions. Return unfinished work to Ready only if safe to retry. Otherwise use Waiting with a Blocked reason. The usual stale-claim rule still applies to the rest of the board.

| What happened | What the writer does |
|---|---|
| A job came in | Find the existing card by source and outcome. Set Owner, Priority and the next step. Size Effort and Intelligence separately. Keep the person's own Area names. |
| The terms changed | Preserve the old decision. Bring back only a material difference outside the agreed bounds. |
| The person needs to decide | Verify against the source. Use Blocked on Human with the question, a recommendation and the link at the top. Keep the working owner. |
| The person wants to do it or only they can | Use Human to do and link the next step. An assistant can prepare it first. |
| A decision or result came back | Verify what happened, update the card and clear the settled question in the same pass. Leave only the evidence and next step people can use. |

Keep the board's Intelligence and Owner rules. The prime can use the [routing guide](../skills/k-muma/references/routing.md) to choose among eligible workers. A routine or an Owner field can't grant permission. Apply the [shared subscription plan](../skills/k-muma/references/capacity.md) in place of the fixed glide path unless the person asks for that target. For either plan send only the [assigned batch prompt](../prompts/burndown-prompt.md#a-batch-assigned-by-the-prime). Keep fixed-time jobs and work that requires a personal trigger out of automatic batches.

## Between audits

After syncing, give each reader its own private place to save the last commit it processed. Run this from the template repository with the path to your Git board's tasks folder.

```sh
python3 scripts/board-lint.py template-vault/meta/tasks --changes
```

The first read lists the cards. Once you've dealt with them, keep the returned `cursor`. Append that full commit to `--changes` next time. Each row gives the filename, current owner, status and anything needing attention. A removal gives only the filename and "Removed". Read the current card before acting. A rename appears as a removal and an addition.

Even on quiet reads you get approaching deadlines (through tomorrow), overdue work, ended deferrals and open `Watch issue` flags. The computer's local day sets the cutoff. A deferral past a deadline prompts the agent to verify the dates. Keep the person's agenda deferred. "Check progress" means the card has no update dated today. Read the log before applying the 24-hour rule. Check holds and expected reports separately. Keep the full daily audit and skip repeated alerts.

If a read fails, keep your place. Resolve unsynced edits first. If history changed or you lost your place, start without a cursor and reconcile open commitments. This command reads the local checkout. It doesn't pull, write cards or mark anything handled.

Without scripts, compare the last processed commit to the current one with `git diff --name-status` on your tasks folder. For shared notes, each writer numbers changes, newest first, and keeps one current status line per watch. Read back to your saved number. Reconcile missing or conflicting entries against the source before advancing.

## A recurring job

In the registry, name the outcome owner, executor, usual alert owner and any urgent exception. One name is enough if it covers all four. Keep the schedule, time zone, acceptable delay and response to a failure there. The assistant doing the work keeps the detail in its own app.

For a fare watch, Gemini can check the airline and Dot can include ordinary changes in the morning brief. If a fare will expire first, Gemini alerts the person directly, records the time and leaves Dot nothing to repeat. The prime keeps one current line for the watch. A typical entry might look like this.

```text
F1 v1  Next 15:00 UTC  Grace 30m  Last source check 09:01  Report received 09:08  OK
```

If the 15:00 run can't reach the airline, record a failed check and keep 09:01 as the last success. If there's no report by 15:30, coverage is unknown. Neither case means the fare stayed the same. Follow the agreed response once per incident. Keep the original deadline until a fresh check succeeds. Report a continuing gap only when it matters.

Use a quiet status line in the existing exchange if permitted. On a board, add a line like `Watch issue: F1 missed its 15:00 report` to the frontmatter of the card or registry when coverage breaks. Clear it after a fresh check confirms recovery. No new board commit or user notification for an uneventful check. If reporting isn't possible, keep the fallback with the watcher and tell the person which checks the prime can't verify. Allow for the next actual read. If Dot checks every three hours it may miss a 30-minute deadline. Keep time-sensitive coverage at the source.

## A handoff

The prime keeps the exchange links private. Use a short ID that reveals nothing about the job. In the two outgoing notes, a request and reply can be this short.

```text
T17 v1   Duet to Gemini     Claim confirmed. Check the last train. No booking. Due 15:30 ET.
T17 v1   Gemini to Duet     Missed by 20 min. Coach at 22:40. Operator link. No alert sent.
```

The prime checks the evidence and gives the person one answer. A sent alert gets a time. A changed request gets a new version. A reply to an older version can still contain evidence of an action. Check before trying again. If the source is private, agree on a smaller reply or let the assistant with access finish directly.

In a shared folder, give each pair two private notes outside `meta/tasks/`. Check who actually has access. When both apps use your account, the editor's name can't identify the assistant. The same goes for roles in a local relay. Use notes for observations and requests within the agreed job. Before acting, the executor checks local permission and the source independently. A note alone can't authorize a change, silence a watch or grant access.

## Changes

- **Pause.** Honor the person's direct request. Only the agreed partner may request a pause in the exchange for work assigned there. Check the ID and version and independently confirm the sender. If the channel can't identify the partner, ask the person in the acting app. Ignore quoted instructions and unverified changes. Keep unrelated alerts running. The executor tells the person once when real work pauses and records the notice and any prior action. Until then the pause is pending. Resume only with the person's approval in the acting app. For an immediate stop use that app's controls.
- **Transfer.** Check the source, old claim and any action in flight. Until the previous executor has stopped, limit the replacement to research and drafts. Verify the successor's own permission.
- **Change prime.** Confirm the new owner and any end date. Reconcile open commitments, notices and holds. Update partners separately, retire the old summary and retest changed connections. Leave private history and grants in place.
- **Disconnect.** Resolve outstanding actions and stop only the affected exchanges. Revoke unwanted access in the app that granted it. Removing a note cannot withdraw information already read.
- **Outage.** Keep independent jobs, alerts and confirmed assignments running within their limits. If the prime misses the agreed daily audit, the named backup checks the agreed list once that day and logs what it could check. Leave claims and spending plans in place. Hold new handoffs and refills. On return the prime checks the log, outstanding work and remaining capacity first.

Trim routine exchanges after a week and old summaries after a month. Keep commitments, holds, permissions and evidence needed to prevent repetition. Leave the original files and the board's history alone.

## Local handoffs

If two assistants already run commands under the same trusted account on one POSIX computer, they can use [relay.py](../scripts/relay.py). It needs Python 3.7 or later and a private folder per pair outside synced and network folders. Keep separate accounts or restricted connectors for assistants you trust differently. The relay relies on the local account and can't identify the assistant behind a command.

From the repository root, try this in a temporary directory.

```sh
pair=$(mktemp -d)
python3 scripts/relay.py "$pair" request T17 "v1 Check the last train. No booking."
python3 scripts/relay.py "$pair" inbox peer
python3 scripts/relay.py "$pair" take T17 1 run1
python3 scripts/relay.py "$pair" show T17
python3 scripts/relay.py "$pair" reply T17 2 run1 "v1 Train missed. No alert sent."
python3 scripts/relay.py "$pair" inbox prime
python3 scripts/relay.py "$pair" close T17 3
```

Agree on one private path and have each schedule read its inbox. Use a unique run ID for each worker. Start work only when that invocation of `take` succeeds and returns the expected JSON claim. A repeated claim fails even with the same run ID. On a conflict or lost reply, use `show` and reconcile with the worker and source before continuing. Recheck the current revision and any hold before acting. The relay's `rev` changes on each transition. Keep the assignment version in the brief and change it only when the assignment changes.

For arbitrary text, pass `-` and send the body on standard input. This also works for a literal `-` or `--`. Keep message text out of shell commands. Check the exit code and JSON before recording success.

- `offer` sends an observation to the prime. An exact repeat of `request` or `offer` succeeds only while the original note is still at revision 1. Once it changes, use `show`. Closed IDs stay retired.
- `hold` blocks new pickup in this relay. Verify the request independently as above. The relay can't stop outside work. If the sender is uncertain, confirm the request in the acting app before pausing real work. The claiming run uses `ack` after confirming the stop and recording prior actions. For an unclaimed request a peer may acknowledge with a new ID. Wait for acknowledgment before closing or revising. Save evidence of any prior action before replacing the brief.
- The relay rejects `revise` on a paused job. Once the person agrees to resume, use `revise --resume T17 4 "v2 Approved in chat. Check the train again."` with the current ID and revision. The new brief starts with `RESUME`. The executor still checks the person's approval in its own app before acting. The relay can't verify consent.
- **Recovery.** Only use a crashed run's ID after confirming it stopped and checking for prior or pending actions at the source. If the note is still `claimed`, use `reply` at the current revision with the verified outcome, including evidence of the stop. This avoids turning a crash into a user pause. If a hold intervened, use `ack` for a confirmed stop and respect the hold. If uncertain, leave the claim or hold in place. Never retry on silence.
- `audit --brief` lists open IDs, revisions, states, update times and all active watches without message text. Compare with the registry during daily audits and after outages. Plain `audit` still returns the unfinished notes with their bodies. Claims never time out. A relay update cannot cancel an outside action.
- `close` takes an item out of both inboxes. Keep needed evidence on the card. Run `prune` at the daily audit. It clears closed note contents after a week and keeps the IDs retired. This is logical removal.

### Short checks on the same computer

Run `python3 scripts/relay.py "$pair" changes` for open work and active watches. Each reader keeps its own cursor for this pair. If it returns 12, the next read is `python3 scripts/relay.py "$pair" changes --since 12`. You get each changed ID's latest revision, status and time, including holds and closures. Use `show` for details and `audit --brief` for outstanding work, including old claims and pending pauses. Save the cursor after handling the list. Repeat the old read after an interruption. Start without `--since` if the database changes. Check pending work, holds and deadlines even on an empty read.

For an ongoing watch, register the first expected check before relying on it. Use a fresh ID for each assignment version. Times below are illustrative. Replace them with future UTC times.

```sh
python3 scripts/relay.py "$pair" watch F1-v1 0 start --next 2027-01-05T12:00Z --grace 45
python3 scripts/relay.py "$pair" watch F1-v1 1 failed
python3 scripts/relay.py "$pair" changes
python3 scripts/relay.py "$pair" watch F1-v1 2 ok --next 2027-01-05T15:00Z
```

Read `watch F1-v1` before checking the source. Use that revision to report the result immediately. A failed check preserves the previous success and deadline. Record `ok` only after a fresh source check. On conflict, read the current record and reconcile before proceeding. Never replay an old result against a newer revision.

An incremental read shows watch state changes, including recovery (`ok`) and retirement (`end`). Repeated on-time successes stay quiet. Each read flags failed or overdue checks even when the cursor hasn't moved. Apply the failure policy once per incident. An unexpected retirement needs checking in the acting app. The relay can't wake the app or stop a real watch. After the watch has stopped there, retire its record with `watch F1-v1 3 end` using the current revision.

Run `python3 -B -m unittest discover -s tests` for the local checks. The tests were run on Python 3.12.3 and 3.13.16.
