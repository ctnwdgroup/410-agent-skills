---
name: break-it-rotation
description: Runs scheduled attacks on your own operation, pairs every break with a cure, closes a break only on an independent retest, banks every finding as a rerunnable fixture, and reports counter-metrics every tick. Use when setting up or running ongoing self-testing of a live operation with agents.
---

# Break-It Rotation

## The idea

- Your own operation gets attacked on a schedule, by lanes whose only job is to break it, before customers or strangers do. Surfaces take turns in a roster. Every defect found enters a pairing discipline that does not let it die quietly, and nothing counts as fixed until an independent retest proves it.

- The rotation is a driver, not a mood. A standing tick plans, collects, audits and dispatches. Quiet ticks write a log line and say nothing. The program runs on records, and its health is three counter-metrics, reported every tick: breaks banked, pairing violations, unretested cures.

## Terms

- Surface: one part of the operation that can be attacked, such as a website, a billing flow or a message pipeline.

- Roster: the list of surfaces the rotation covers, one row per surface with its settings.

- Tick: one scheduled run of the driver, the script that plans and dispatches the work.

- Lane: one agent doing one dispatched task. A break lane attacks a surface, a cure lane fixes what was found, and a retest lane checks the fix.

- Break and cure: a break is a defect found by a break lane; its cure is the fix assigned to it.

- Fixture: a saved reproduction of a defect that a later lane can rerun without the finder present.

## The six parts of the loop

- Trigger. A standing schedule runs one driver tick at a fixed cadence. A gated change to a surface also makes that surface retest-due at the next tick, in addition to its place in the rotation.

- Bounded action. One tick does exactly this, in order: compute the plan from the roster and state; collect closes from lanes it dispatched; escalate overdue lanes; audit the pairs; dispatch what the plan offers inside free capacity; write the tick line.

- Verification. The driver verifies itself every tick: the plan parses, the pair audit runs, and collected grades are checked against the runner's own completion records, so a job that vanishes without a grade is an escalation, not a pass.

- Stopping conditions. Per lane, a return window by work class. Per surface, a minimum pacing interval between cycle starts, so the operation is tested continuously and never hammered flat-out. The driver stops dispatching entirely, and says so in the tick report, when the pair audit fails twice in a row or its record store is unreachable. It never stops silently.

- Guardrails. The driver dispatches only roster rows and only inside its own capacity pool. It has no mechanism to borrow lanes, surfaces or items reserved for interactive work; borrowing happens only on the owner's explicit word, never by inference.

- Handoff. Every tick appends one line to the driver log and rewrites a short last-tick summary: fires, pairs created, grades collected, open breaks, escalations. The tick reports to a human only on a severe break banked, a lane past twice its window, a pairing violation, a roster row whose servable state changed, or a failing grade. Everything else stays in the log.

## The pairing rule

- Every break registers with its paired cure. Registration order is cure first, queued, then break. If the break registration fails, the cure is closed stopped in the same step. An unpaired break does not stand, and an unpaired break does not count as registered.

- Item keys are deterministic pairs: a break key and a cure key built from the surface and the date, with a numeric suffix on collision. Each item's note names its partner and the retest loop it belongs to.

- One writer per surface. The break item holds the surface claim; the cure item holds no claim until its lane is dispatched, and by then the break has closed and released the surface. A pair that claims its surface twice conflicts with itself.

- When a break lane banks a fixture, the paired cure item is the assignment of record. The cure ships through the standing gate chain for that class of work. When the cure closes, the surface becomes retest-due at the head of the next tick. Retest-first is a property of the queue order, not a hope.

- A queued cure has exactly three exits, all mechanical: its break is still active, so it waits; its break closed with open breaks on the surface, so the next tick dispatches it; its break closed with zero open breaks or stopped without a completed cycle, so the next tick disposes it, closed stopped, with the open breaks transferred to the surface's next pair. A queued cure surviving past the first tick that sees its break closed is a mechanism failure, never an expected state.

- Deadlock precedence. When a queued cure holds the key its surface's retest registration needs, the cure slots before that retest and the retest defers with the reason named. The other order deadlocks: the retest cannot register until the cure leaves, and the cure cannot leave until it dispatches.

- The pair audit runs every tick and checks every active break and cure item for both links. Violations are named in the tick report the same tick they are found.

## Retest discipline

- A break closes only on a retest pass recorded by a retest lane's own close. A patch landing is not a close, a cure lane saying it fixed the problem is not a close, and the driver never infers a close from either.

- Where a surface has a known verification trap, the retest method is named in the roster row and is not negotiable. The standing example: on surfaces where a same-session read-back can show the checker's own writes, verification is a fresh-session read-back, never the session that made the change.

- Collecting a cure close makes its surface retest-due at the head of the next tick, ahead of fresh attacks and ahead of pacing. Cures are the fastest thing in the system to verify, because an unverified cure is indistinguishable from no cure.

## Fixtures

- Any defect a break lane finds is banked as a permanent fixture in that surface's fixture record in the same pass that finds it, not batched for later. The fixture is the reproduction: inputs, conditions and the observed wrong output, in a form a later lane can rerun without the finder present.

- A break counts only with reproduction evidence attached. A report of a defect with no rerunnable fixture is a claim, and claims do not enter the metrics.

- Banked fixtures are the surface's regression battery. A change to a surface reruns its battery before the surface counts as covered again.

## Capacity and pacing

- The driver runs a fixed pool of concurrent lanes for all of break, cure and retest work combined. Dispatch priority inside the pool: retest-due cycles first, cure dispatches second, fresh attacks last. Dispositions consume no lane slot.

- A lane mid-task is never pre-empted. In-flight claims are respected by the plan; the rotation works around running work instead of interrupting it.

- Surfaces the driver cannot honestly serve are listed as unservable in every tick rather than silently skipped: unbuilt surfaces, surfaces inside a closed test window, surfaces another standing process owns. Pretended coverage is worse than admitted absence, because it reads as safety.

## The fences

Every lane brief the driver writes carries the fences for its surface class. The concepts are fixed; the specifics belong to the operation running the rotation.

- Simulated value only. Money movement runs in test modes and fixture tenants. Real value movement is always a human gate and never a lane's side effect.

- Regulated surfaces are read-only. No test sends outside standing fixtures, and nothing files or submits without the human gate for that surface.

- Live payloads stay inert. Volume and load run against staging copies, never against live data at scale.

- Fixture identities only. On third-party systems, lanes touch test fixtures created for the purpose, never real customer records.

- Write to the destination. This fence covers deploy targets: write directly to the exact destination path with overwrite, and never stage under one name and rename into place, because some hosts truncate a file on rename. A local record store is a different case, covered in decision-shelf, which requires a temporary file swapped in atomically so a crash never leaves a half-written store. Same verb, different domains.

- Close what you open. A lane closes the sessions, tabs and handles it opened, or names the one it left open and why in its close.

## Enforcement checks

- Pair audit. Check: every tick runs the audit over all active break and cure items and both links resolve. A violation is named in the tick report by item key. An unpaired break does not count as registered, so the metrics cannot be flattered by orphan work.

- Retest-only close. Check: every closed break in the record carries a retest lane's pass as its closing event. A close whose evidence is a patch, a deploy or a cure lane's word is re-opened on sight during any audit.

- Fixture test. Check: each banked break names a fixture record written in the same pass. A break with no fixture, or a fixture timestamped later than the break's close, fails the tick that finds it.

- Window test. Check: lane dispatch records carry the window for their class, and the tick compares now against dispatch plus twice the window. An overdue lane appears in the tick report by name; there is no path where it ages quietly.

- Self-verification. Check: the tick's own outputs exist, the log line appended and the summary rewritten, and the collected grades reconcile with the runner's completion list. A tick that cannot reconcile reports itself as the incident.

## Quantified bars

- Tick cadence (default): every 30 minutes.

- Return windows by work class (defaults): light break 120 minutes, standard break 180 minutes, deep break 240 minutes, cure 240 minutes, retest 120 minutes. A roster row may set tighter windows; the row wins.

- Escalation bar: a lane past 2 times its return window with no close is named in the tick report, and its surface re-enters the fire queue. Fixed.

- Capacity (default): 4 concurrent driver lanes across break, cure and retest combined. The pool size is a property of the operation's budget, set once and changed deliberately, never by the driver mid-tick.

- Pairing violations bar: zero. Fixed. Any violation is reportable the tick it is found.

- Reporting thresholds: a break at the top two severity levels, a lane past twice its window, a pairing violation, a servable-state change, or a failing grade. Anything below that threshold lives in the log. Fixed.

- Counter-metrics, every tick, no exceptions: breaks banked, breaks closed by retest, open breaks, pairing violations, unretested cures. A tick summary missing any of them is an incomplete tick.

## Failure taxonomy

- The orphan cure. Symptom: cure items accumulate in the queue and start blocking their surfaces' next registrations. Detection: a queued cure whose break closed more than one tick ago. Cure: the three-exit lifecycle, enforced mechanically by the plan; a cure with no exit is a driver bug, not a backlog.

- The registration deadlock. Symptom: a surface stalls for consecutive ticks with a retest due and a cure queued, neither moving. Detection: the plan defers the same retest twice for the same key conflict. Cure: key-block precedence, the cure slots first and the retest re-offers after the cure closes.

- The patch-landed close. Symptom: open break counts fall while the defects are still live. Detection: a closed break whose closing event is not a retest pass. Cure: re-open the break, and treat the false close as a record defect in its own right.

- The silent lane. Symptom: a dispatched lane ages past its window with no heartbeat and no close, and nobody notices until a human asks. Detection: the window test at every tick. Cure: escalate by name at twice the window, re-enter the surface into the fire queue, and never let a status label stand in for a close.

- The vanished job. Symptom: a dispatched pass completes according to the runner but no grade exists. Detection: reconciliation between the completion list and the grade records. Cure: escalate; a missing grade is never read as a pass, and the pass reruns.

- Pretended coverage. Symptom: the roster claims surfaces the driver never actually fires on. Detection: a row with no fires and no unservable marking across a full rotation cycle. Cure: mark the row unservable with the reason, in the open, until the blocker clears.

## Edge cases and non-goals

- A surface mid-change by another process is skipped by the plan, not attacked through. The rotation tests the operation's steady state and its gated changes, not somebody else's work in progress.

- Change-triggered retests do not reset a surface's rotation place; they add a battery run at the head of the queue. A surface under heavy change gets more retests, not a free pass on its regular cycle.

- Severity is assigned at banking time from the reproduction, not from the finder's enthusiasm. Disputes about severity never delay the pairing, the fixture or the cure queue; the pair proceeds at the recorded severity and the dispute is a note on the item.

- Non-goals: this skill does not design the attacks, write the cures, or set the gates a cure ships through. It governs the rotation, the pairing, the evidence standard and the metrics that keep the whole program honest.

## Worked example

A roster carries four surfaces: a public website, a billing flow, a messaging pipeline and an internal dashboard. The tick cadence is 30 minutes and the pool is 4 lanes.

On Tuesday's third tick the plan fires a break lane on the billing flow. The lane finds that a refund confirmation shows the wrong currency symbol for one fixture tenant, reproduces it twice, and banks the fixture in the same pass. Registration had already created the paired cure, queued, before the break lane spawned.

The cure dispatches on the next tick, ships a fix through the billing gate chain, and closes. The surface goes retest-due at the head of the following tick. The retest lane reruns the banked fixture plus the surface's battery in a fresh session, records a pass, and only then does the break close. The tick line reads: fires 1, pairs 1, grades 1, breaks banked 1, closed by retest 1, pairing violations 0, unretested cures 0. Nothing was reported to a human, because nothing crossed a reporting threshold. The log is the handoff.

## Related work

Red-team exercises, where a team's job is to attack its own organization the way an adversary would, and chaos testing, such as Netflix's Chaos Monkey, which randomly terminates virtual machine instances and containers in production, rest on one idea: break your own system on purpose before someone else does. The core idea is theirs. Ours adds the bookkeeping around each break: a cure paired with every break, a break closed only by an independent retest, every finding banked as a rerunnable fixture, and counter-metrics on every tick, so the program cannot report progress it has not proven.

## Origin

Born from an operation whose self-testing kept producing findings that were announced, patched and declared fixed without anyone re-testing them, while other findings sat in queues with no owner and no exit.

## Rigor changelog

- Dec 17, 2026: written to publication standard with core rules, the pairing rule and retest discipline stated as mechanics, Enforcement checks, Quantified bars, a Failure taxonomy, Edge cases and non-goals, and one Worked example. The fixed bars are the pairing violation count (zero), the escalation bar (twice the return window) and the retest-only close rule. Windows, cadence and pool size are marked as defaults the roster may tighten.

- Dec 18, 2026: added the Agent Skills header block, the folder name break-it-rotation, Terms, Related work, and a line separating this skill's no-rename rule for deploy targets from decision-shelf's atomic-swap rule for local records.
