---
name: escape-brake
description: Charges a defect found after a gate passed it to the stage that let it through, raises that stage's inspection depth by fixed arithmetic until it runs a clean window, and keeps an append-only ledger as the count of record. Use when running multi-stage agent pipelines with review gates, after any defect is found downstream of a gate that passed it.
---

# Escape Brake

## What an escape is

- An escape is any defect found after the gate that should have caught it has passed the work. The defect is charged to the stage that let it through, not to the person or lane that eventually noticed it.

- Record errors count as escapes. A wrong figure, a wrong name or a stale state written into a record of consequence is a defect that passed a gate, and it brakes the same way a customer-facing defect does.

- An escape is a fact about the pipeline, not a verdict on a worker. The brake exists because gates quietly get optimized for speed until something slips, and nothing in a normal review forces the depth back up. The brake is arithmetic, so it does not need a meeting, a mood or a ruling to trigger.

## The brake

- When an escape is confirmed, the charged stage escalates automatically: its inspection depth rises by 4 checker seats on the next gated items in that class of work. A seat is one independent check pass by a checker that did not do the work, run before the gate can pass the item.

- The raised depth stays until the stage runs 10 consecutive clean gated items in that class. Clean means the item passed at the raised depth with no defect found by any seat and no escape found later.

- A second escape in the same class while the stage is already escalated adds 4 more seats and restarts the clean window at zero. Escalation stacks; it never averages out.

- Escalation applies to the class of work, not to one item. If a class cannot name its items, it cannot run the brake, and that gap is itself reported as a defect in the pipeline.

- Nobody waives the brake by judgment. The only exits are the clean window completing, or the class being retired entirely.

## The ledger

- Every escape is appended to a standing escape ledger: date, the defect in one line, the stage charged, the evidence that proves it escaped rather than originated downstream, and the seat count in force after the entry.

- The ledger is append-only. Entries are never edited and never deleted. A correction is a new entry that names the entry it corrects and states what was wrong; the original stands, because a ledger that can be rewritten cannot be counted.

- The ledger is the count of record. Any report of escape rates, stage health or clean windows reads from the ledger, never from memory or from a summary someone wrote about it.

- An escape also banks a permanent test fixture wherever the pipeline keeps fixtures: the exact input or condition that slipped through joins the stage's standing test set, so the same defect has to be caught by construction next time.

## Enforcement checks

- Charge test. Check: the ledger entry names the gate the defect passed and the evidence it passed, such as the gate's pass record beside the later finding. An entry that cannot show the pass is a new defect found at the right stage, not an escape, and it is recorded as ordinary work instead.

- Seat count test. Check: while a stage is escalated, sample its gated items and count the independent check passes actually run before the pass was recorded. An item passed at the old depth during escalation is a violation, detectable from the gate records alone.

- Window test. Check: the clean window is counted from ledger and gate records, item by item, in order. A stage claiming de-escalation without 10 consecutive clean items in the record is still escalated, whatever its status field says.

- Ledger integrity test. Check: entry count and entry hashes or line positions only ever grow. Any rewrite, reorder or disappearance is a pipeline incident in its own right, reported at the highest severity the operation uses.

- Fixture test. Check: the escaped condition exists in the charged stage's test set within one working day of the ledger entry. A missing fixture means the escape bought nothing, and that gap is charged as a second, smaller escape against the same stage.

## Quantified bars

- Seat step (default): plus 4 seats per escape, stacking. A pipeline may set a different step for a class; the step in force is written in the ledger entry that applies it.

- Clean window (default): 10 consecutive clean gated items in the class to de-escalate.

- Fixture banking deadline (default): the escaped condition is in the stage's test set within 1 working day of the ledger entry.

- Ledger entry deadline (default): the escape is appended the same working day it is confirmed. An unlogged escape is treated as an uncharged one, and the delay is noted in the entry when it lands.

- Review cadence (default): the ledger is read whole once a week, and any stage escalated for more than 4 consecutive weeks gets a structural review of the stage itself, because seats treat symptoms and a month at raised depth means the stage, not the items, is broken.

## Failure taxonomy

- The quiet optimization. Symptom: a stage's pass rate and speed both improve for weeks, then a defect surfaces far downstream. Detection: an escape whose gate record shows thin checks at pass time. Cure: the brake applies, and the stage's speed gains during the thin period are treated as suspect until the clean window completes.

- The downstream blame. Symptom: the team that found the defect gets charged with it and the gate that passed it hears nothing. Detection: an incident record with no ledger entry naming a charged stage. Cure: run the charge test, write the entry, and let the brake fall where the evidence puts it.

- The paper de-escalation. Symptom: a stage reports itself back to normal depth while its items still slip. Detection: the window test fails against the records. Cure: the stage stays escalated, the false claim is logged as a record error, and record errors are escapes.

- The edited ledger. Symptom: counts in reports stop matching counts anyone can reproduce. Detection: the integrity test. Cure: restore from the append-only copies, log the rewrite as an incident, and never let the ledger live in exactly one writable place again.

- The unbanked escape. Symptom: the same defect escapes twice through the same stage months apart. Detection: the fixture test, run late. Cure: bank the fixture, and count the repeat as a second escape with its own seat step, because the first one bought nothing.

## Edge cases and non-goals

- A defect caught by any check that runs before the item's gate completes is a catch, not an escape: a pre-ship veto, a watcher, a kill switch, a drift restore, or the stage's own checkers. Catches are logged in their own records and never enter the ledger. Staging finds are catches by definition; nothing in staging has passed a gate yet.

- A candidate that cannot be proven an escape from a filed record is not counted. It is listed as considered and not counted, with the reason, at the end of the ledger. A ledger that cries wolf gets ignored, and then it protects nothing.

- A defect in work that never went through a gate is a process gap, not an escape. The fix is to gate the work; the brake has nothing to charge until a gate exists.

- Severity does not change the arithmetic. A small escape and a large one both step the seats by the same amount, because the brake measures gate reliability, not damage. Damage is handled by the incident process, separately.

- A stage with very low volume still runs the brake; its clean window is counted in items, not days, so a quiet stage may stay escalated for a long time. That is correct behavior, not a bug to route around.

- Non-goals: this skill does not design the gates, set their pass criteria, or judge the defect itself. It governs what happens to inspection depth after a gate is proven to have missed something, and it keeps the count honest.

## Worked example

A four-stage pipeline drafts, checks facts, checks voice, and ships a weekly digest. In week 6 a reader reports a figure in the shipped digest that contradicts the source document. The fact-check stage had passed the item.

The charge test confirms the escape: the gate record shows a pass, the reader's evidence shows the defect in the shipped bytes. The entry lands in the ledger the same day, charging the fact-check stage, and its depth rises from 2 seats to 6 on digest items. The wrong-figure condition becomes a fixture in that stage's test set the next day.

The stage then runs 10 consecutive clean digest items at 6 seats and de-escalates back to 2. In week 9 a stale date ships in the same class while a different stage is mid-window; that stage takes its own plus 4 and its own window starts at zero. Nobody met about either one. The ledger shows both, and the weekly read shows two stages at raised depth and one clean window completed.

## Related work

Two quality-control practices from manufacturing cover the same ground. Acceptance sampling under MIL-STD-105E, carried on today as ANSI/ASQ Z1.4, switches a supplier from normal to tightened inspection when 2 of 5 or fewer consecutive lots are rejected, and back to normal after 5 consecutive lots are accepted on tightened inspection. Controlled shipping in automotive supply, at the levels known as CS1 and CS2, adds a redundant full inspection after a quality escape, first by the supplier's own staff and then by an approved third party if that fails or the problem is severe, until the root cause is proven fixed. The core idea is theirs: after a miss, inspection gets stricter automatically and stays stricter until the record shows it can relax. Ours adds the charge to the specific stage that let the defect through, extra independent checkers on that stage rather than a stricter pass mark or a separate inspection wall, stacking on repeat escapes, an append-only ledger as the count of record, and a permanent test fixture for every escape.

## Origin

Born from a run of defects slipping gates that had already verified the work, where each slip was fixed as an isolated incident and the gates that missed them kept the depth that had just failed.

## Rigor changelog

- Dec 17, 2026: written to publication standard with core rules, Enforcement checks, Quantified bars, a Failure taxonomy, Edge cases and non-goals, and one Worked example. The seat step (plus 4, stacking) and the clean window (10 consecutive clean gated items) are stated as defaults: the standing defaults we run, marked as defaults. The ledger rules (append-only, corrections as new entries, ledger as the count of record, unprovable candidates listed as considered and not counted) are stated as requirements, not conventions.

- Dec 18, 2026: added the Agent Skills header block, the folder name escape-brake, and Related work. Corrected the Dec 17 line, which called the seat step and clean window values from the originating practice; they are our own standing defaults.
