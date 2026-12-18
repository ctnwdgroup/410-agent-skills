---
name: decision-shelf
description: The ruling lifecycle behind a queue of decisions for a human, covering what may become a card, how duplicate and settled questions are refused, how a ruling is recorded, and when it counts as applied. Use when agents need a human's call on judgment, taste, money or gates, and when building or running the queue those calls go into.
---

# Decision Shelf

## What this skill is

- Every operation that runs agents eventually buries its human. Blockers hide inside lane reports, questions get dropped into chat scroll, open calls rot in paragraphs nobody re-reads, and the same settled question gets asked again by a lane that never saw the answer.

- This skill is not the queue. Plenty of tools list pending decisions. This skill is the ruling lifecycle behind the queue: what may become a card, how cards collide, what a ruling is, and the exact point at which a ruling counts as applied. The queue is a surface. The lifecycle is the discipline.

## What becomes a card

- Every blocker or judgment call that needs the human decision-maker becomes a card, added in the same pass that finds it. Not a line in a report, not a question in chat, not an open-call paragraph. If a worker is blocked on the human and there is no card, the worker did not finish its job.

- Before a card is created, the record is checked: the saved decisions, the live state of the thing in question, the standing rules. A card is for a call only the human can make. Facts a worker can check never become cards, and asking the human for a fact is a defect, not diligence.

- Four things are never cards. Settled calls, which the collision rules refuse mechanically. Work inside standing authority, which the worker does and reports. Facts, covered above. And exact-bytes approval: anything that needs the human's eyes on literal final text, a send, a post, a filing, stays in the working channel where the bytes are in front of them. A card asks for a direction ruling, never for approval of exact bytes. The most a card may ask is whether to show the exact bytes in the channel or skip the item.

- Cards are for judgment, taste, money and gates: the calls where being wrong costs more than the interruption of asking.

## Card grammar

- Key. A stable, unique key naming the decision, not the worker and not the day, unless the decision itself is dated. Keys are how collisions are detected, so a key names the call in the shortest form another worker would also choose.

- Question. One question, answerable by a single tap or a single short reply. If it needs a paragraph to parse, it is two cards or it is not ready.

- Context. Two lines at most: what is true, with real numbers from a named source, and what hangs on the call. No pitch and no steering toward the worker's favorite option.

- Options. Two to four, mutually exclusive, and every one a real outcome the worker will actually execute. Each option carries a label that stands alone as the ruling text, and a plain statement of what happens next if it is chosen. No placeholder option that means ask me again.

- Priority. A small fixed scale, with the top reserved for money moving, a customer date, or a call that expires today. Priority orders the shelf, so inflating it steals the human's eyes from the calls that earned it.

- Source. The file, record or thread the call came from, so anyone can audit the card without asking its author.

- Deadline and expiry. A deadline in human words for the card face. An expiry date only when the call genuinely dies on a day; an expired card closes itself, and expiry is never reported as if it were a ruling.

## Collision rules

- One open card per key. Adding a card whose key is already open merges: the newer fields win where they are set, the owner list grows, and the history notes the merge. There is never a duplicate. A worker that merges therefore sends the full best version of the card, not a fragment, because its options replace the ones already shelved.

- Settled is settled. Adding a card over a key that has been ruled is refused, mechanically, by the card store itself, not by a worker remembering. A ruled call is never re-asked.

- The only door back is reopening with written new evidence: a change, a failure signal, or a drift hit since the ruling. A new worker not knowing about the ruling is not evidence. Asking again in case is not evidence. The reopened card carries the reason in its history, and the original ruled card stays in the record.

- A fresh card over a key that is neither open nor ruled supersedes the old card, and the supersession is recorded.

- The store dedupes keys, not meanings. Two keys for one decision is a worker discipline failure the code cannot catch; the check-the-record step before adding is where it is caught, by a worker who looked.

## Rulings in

- A ruling names a key and one of that card's option labels, exactly. The recorder checks the key is still open and the label matches an option word for word before anything is written. A label that does not match gets clarified, never guessed into the record.

- Recording a ruling flips the card to ruled and creates an unapplied answer. Recording is not acting. Anything the ruling touches that carries its own gate, a deploy, a send, money, exact bytes, still passes that gate on the way through. A ruling that says go opens the gate sequence; it does not skip it.

## Applied means accepted

- An answer counts as applied only when the owner of the follow-through has taken it and the next action is laned or done. Seen is not applied. Acknowledged is not applied. A ruling that waits on a dead session is not applied; routing falls to the coordinator, who lanes the work fresh or does it directly, because a ruling never waits on a corpse.

- Routing order: the owning worker if it is still alive and holds the context; otherwise the coordinator. The routing carries the card's context, source and the chosen option's stated consequence, so the follow-through starts from the record, not from a retelling.

- Unapplied answers resurface on a tick until they are applied. The tick is a script, not an agent on a clock: it costs nothing while the answer list is empty, and it wakes an agent only when unapplied rulings exist. Silence from the tick means nothing is waiting. That is the point of it.

## One writer

- The card store has exactly one writer: the tool that owns it. Workers never hand-edit the store files. Every write is locked, written to a temporary file and atomically replaced, so parallel workers cannot corrupt the shelf.

- That rule covers local records the tool owns: write to a temporary file, then swap it into place atomically, so a crash never leaves a half-written store. Publishing to a deploy target is a different case, covered in break-it-rotation, which bans staging under one name and renaming into place because some hosts truncate on rename. Same verb, different domains.

- The human-facing surface is rendered from the store after every change. A rendered view is a snapshot, not a live view, and a stale snapshot showing ruled cards as open is a known failure to guard against by rebuilding, not a mystery to debug.

## Enforcement checks

- No-card test. Check: any worker close that reports being blocked on the human names a card key. A blocked close with no key is an unfinished job, detectable from the close record alone.

- Record-first test. Check: each card's source field points at the record that was checked before the card existed. A card whose question is answerable from its own source record is a violation, and it is closed as a defect with the answer recorded, so the pattern stays countable.

- Collision test. Check: the store refuses a duplicate open key and refuses a ruled key without a reopening reason. Both refusals are mechanical and testable; a shelf where either can be bypassed by editing a file has already failed the one-writer rule.

- Exact-label test. Check: every recorded ruling's label matches one of its card's option labels word for word. A ruling recorded from a paraphrase is a record error, corrected by a new entry that names it.

- Applied test. Check: an answer marked applied names who took it and what the next action is. An applied mark with no owner and no laned action is false on its face, and the tick treats it as unapplied.

- Resurface test. Check: while any answer is unapplied, the tick surfaces it. An unapplied answer older than one tick interval that nobody was shown is a tick failure, not a routing delay.

## Quantified bars

- Options per card: 2 to 4. Fixed.

- Context length: 2 lines at most. Fixed.

- Priority scale (default): 5 levels, top level reserved for money, a customer date, or same-day expiry.

- Tick interval (default): 15 minutes, or an event hook on the answer store where one exists. The tick is a script either way; the interval only sets how stale an unapplied ruling can get before it resurfaces.

- Reopening bar: written new evidence, named in the card's history. Fixed. No evidence, no reopening, no exceptions for seniority or urgency.

- Duplicate bar: zero open duplicates per key, enforced by the store. Fixed.

## Failure taxonomy

- The buried blocker. Symptom: work stalls for days and the human learns about the blocker by asking why nothing moved. Detection: a blocked close with no card key, or a stall with no card anywhere in the store. Cure: card it in the same pass, and count the late card against the worker's close, because the shelf only works if creating the card is part of finishing.

- The re-asked ruling. Symptom: the human is asked to decide something they already decided, and trust in the whole shelf drops. Detection: a refused add over a ruled key, or a duplicate question found by the record-first test. Cure: the refusal stands, the asker reads the ruling, and the attempt is noted so repeat askers are visible.

- The seen-and-stranded ruling. Symptom: the human ruled, everyone relaxed, and nothing happened. Detection: an answer sitting unapplied across multiple ticks. Cure: the tick keeps resurfacing it, routing falls to the coordinator when the owner is gone, and applied is never marked until the next action exists.

- The fragment merge. Symptom: a card's careful options get replaced by a thinner version from a second worker. Detection: a merge event whose incoming card is missing fields the shelved card had. Cure: the merging worker resubmits the full best version; the merge rule is documented at the point of adding, not discovered after the damage.

- The stale shelf. Symptom: the human rules on cards that were already settled, or misses new ones, because the rendered view is old. Detection: the view's build time predates the latest store change. Cure: rebuild after every change, and treat any ruling taken from a stale view as unrecorded until it is checked against the store.

- The exact-bytes smuggle. Symptom: a card asks the human to approve literal final text by tapping a label, and the approval gets cited later as if the bytes were reviewed. Detection: a card whose options quote the full text to be sent or filed. Cure: pull the card, move the bytes to the working channel, and re-card only the direction question, if one remains.

## Edge cases and non-goals

- Expiry is not a ruling. An expired card closes itself and is reported as expired, never folded into ruling counts, because a call that died of old age was not decided.

- A ruling on a card with an image or a render is a direction ruling on what the human saw, at review quality. It is never exact-bytes approval of the underlying file, and the gates that govern the file still apply in full.

- Two humans, or a human and a deputy, ruling the same card: the first recorded ruling stands, and the second is a reopening question that needs evidence like any other. Authority disputes are settled outside the shelf; the shelf records, it does not referee.

- Non-goals: this skill does not decide anything, rank the human's values, or replace the working channel for detailed review. It governs how a call reaches the human, how the answer is recorded, and how the follow-through is proven to have started.

## Worked example

A worker building an intake form hits a call it cannot make: should the form add an optional email field, or stay mobile-only? The worker first checks the record, finds no prior ruling and no fact that settles it, and adds a card in the same pass. Key: intake-email-field. Question: one line. Context: two lines, mobile stays required either way, and the call is whether an optional field rides alongside. Options: add the optional field, with what happens next stated; or mobile only, with its consequence stated. Priority: middle of the scale, because it blocks a build path but nothing expires today.

That evening the human taps the first option. The recorder checks the label matches word for word, records the ruling, and the answer sits unapplied. The tick surfaces it. The owning worker is still running, so the ruling routes there with the card's context and source attached. The worker lanes the form change as its next action and only then is the answer marked applied, naming the worker and the action. A week later a different worker, mid-build, tries to add a card asking the same question under a new key. The record-first test catches it: the ruling already exists, the new card closes as a defect, and the worker builds to the ruling instead.

## Related work

Architecture decision records, or ADRs, are a software practice: one document per important decision, with its context and consequences, such as in Michael Nygard's template. A recorded ADR is treated as immutable; existing information is not altered, and a change of course is made by adding new information or by a new record that supersedes the old one. The core idea is theirs: a settled decision is a record that gets superseded, never rewritten. Ours adds what happens before and after the record: what may become a question for the human at all, a store that mechanically refuses to re-ask a settled question without written new evidence, and the rule that a ruling counts as applied only once the next action is already moving.

## Origin

Born from blockers buried in reports and chat scroll, rulings that were seen and never acted on, and settled questions re-asked by workers who had never seen the answer.

## Rigor changelog

- Dec 17, 2026: written to publication standard with core rules, the card grammar and collision rules stated as mechanics, Enforcement checks, Quantified bars, a Failure taxonomy, Edge cases and non-goals, and one Worked example. The fixed bars are the option count (2 to 4), the context limit (2 lines), the reopening bar (written new evidence) and the duplicate bar (zero, enforced by the store). The tick interval and priority scale depth are marked as defaults.

- Dec 18, 2026: added the Agent Skills header block, the folder name decision-shelf, Related work, and a line separating this skill's atomic-swap rule for local records from break-it-rotation's no-rename rule for deploy targets.
