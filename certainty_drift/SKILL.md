# Certainty Drift

## The rule

- A draft written in the owner's voice carries the owner's certainty, claim by claim. Where the source hedges, the draft hedges. Where the source commits, the draft commits. Nothing in between is a style choice; it is a defect.

- Source-only drafting stops invented facts. This skill stops invented certainty, which is the quieter failure: the facts survive the draft and the confidence does not.

- Run the certainty check on every draft in the owner's voice before it reaches the owner or anyone else. A draft that has not been checked has not been finished.

## The marker sets

- Hedge markers signal a claim the owner left open: I think, usually, probably, maybe, might, I guess, kind of, most of the time, I would say, seems like. The list is a starting set; tune it to the owner's actual speech and keep the tuned set in one place.

- Absolute markers signal a claim the owner closed: always, never, guaranteed, every, every single, without exception, proven to, will definitely, and any flat percentage stated as a certainty. An absolute in the draft that the source never made is the loudest form of drift.

- Markers are matched as whole words, case-insensitive, against the source text and the draft text separately. A marker counts only where it appears; a marker present in both source and draft is preserved certainty, not drift.

## The three flag classes

- Upgrade. The source hedges a claim and the draft states it flat or adds an absolute the source never used. This is the worst class, because a reader acts on the draft's confidence, not the owner's.

- Dropped hedge. The source hedges and the draft drops every hedge without adding an absolute. The sentence reads as a plain fact where the owner gave an opinion. Flagged for review rather than failed outright, because some drops are honest compression; a human decides.

- Softening. The source commits, with an absolute and no hedge, and the draft adds a hedge. Softening a commitment the owner made on purpose is drift in the other direction and fails the same way an upgrade does.

- A clean run prints a pass. Any upgrade or softening prints a fail and names the markers on both sides, so the fix is a wording change, not an argument.

## The self-test requirement

- The checker ships with a self-test and the self-test is part of the skill, not an extra. It carries planted cases for each flag class and clean cases that must not flag, including a hedged source repeated faithfully and a committed source repeated faithfully.

- The bar is exact: every planted drift caught, zero false positives on the clean cases. A checker that fails its self-test does not run on drafts; fix the checker first.

- When a real drift slips past the checker and a human catches it, that pair joins the self-test as a new case before the next draft runs. The test set grows from escapes, never from theory.

## Enforcement checks

- Check ran. Check: the draft's delivery record names the checker run and its verdict. A draft in the owner's voice with no recorded run is unfinished work, detectable by the missing record.

- Self-test current. Check: the self-test passes on the day the checker is used, and the planted-case count only grows. A shrinking or stale test set is a violation visible in the checker's own history.

- Flag disposition. Check: every upgrade and softening flag is resolved by editing the draft back to the source's certainty, never by arguing the flag away in a note. The dropped-hedge class resolves by a human decision recorded beside the draft.

- Semantic residue. Check: the checker grades markers, not meaning. A claim can keep its markers and still change its meaning, so a human reads one flagged or borderline claim per draft against the source with their own eyes. The record of that read is a line in the delivery note.

## Quantified bars

- Planted-case bar: 3 cases per flag class minimum in the self-test, plus every real escape ever caught, added within one working day of the catch. This bar is fixed.

- False-positive bar: zero on the clean cases in the self-test. Fixed.

- Coverage bar: every draft in the owner's voice, every time, including short ones. A two-line message drifts as easily as a page. Fixed.

- Marker review cadence (default): re-read the marker sets against recent owner speech every 30 days, because owners pick up new hedges and new absolutes and a stale marker set misses both.

## Failure taxonomy

- The confident rewrite. Symptom: the owner reads the draft and says they never claimed that. Detection: an upgrade flag, or the owner's correction after delivery. Cure: restore the source's hedge word for word, and add the pair to the self-test.

- The quiet softening. Symptom: a commitment the owner made on purpose comes back as a suggestion, and the reader treats it as optional. Detection: a softening flag. Cure: restore the absolute, and check whether the drafter was sanding an edge the owner wanted kept.

- The compression drop. Symptom: a hedged opinion reads as settled fact because the hedge was cut for length. Detection: a dropped-hedge flag. Cure: put the hedge back and cut words somewhere that carries no certainty.

- Marker blindness. Symptom: drift the checker never flags because the owner's real hedge is not in the marker set. Detection: a human catch on a clean run. Cure: add the marker, add the pair to the self-test, and re-run recent drafts.

- Meaning drift under clean markers. Symptom: the markers match and the claim still moved. Detection: the human spot read in the enforcement checks. Cure: fix the sentence against the source, and treat the case as a checker limit, not a checker failure; the taxonomy records it so the limit stays known.

## Edge cases and non-goals

- Quoted speech keeps its own certainty. When the draft quotes a third party, that party's markers are theirs; the check applies to the owner's claims around the quote, not inside it.

- Deliberate re-voicing is the owner's call. If the owner instructs a stronger or softer version of their own claim, that instruction is the new source and the draft is checked against it.

- Numbers are claims. A rounded or sharpened figure in the draft is drift even when every word marker matches; the human spot read covers figures first.

- Non-goals: this skill does not grade style, grammar, tone or persuasiveness, and it does not make a draft more convincing. It keeps a draft honest about how sure the owner actually was. Locked regulatory or filing text is never drafting input and stays outside this skill entirely.

## Worked example

The owner's recorded words on a new onboarding flow: "I think it usually cuts setup time, and we never charge for the migration itself."

A draft comes back: "The new onboarding flow cuts setup time, and we probably will not charge for the migration itself."

The checker flags two crossings. The first sentence dropped the hedge and states an opinion as a fact. The second softens a flat commitment, never, into a probability. The corrected draft restores both: "I think it usually cuts setup time, and we never charge for the migration itself." Both pairs join the self-test, one under dropped hedge, one under softening.

## Origin

Born from drafts that kept upgrading an owner's "I think" into flat claims and softening the claims the owner had made flat, in a voice the readers trusted as the owner's own.

## Rigor changelog

- Dec 17, 2026: written to publication standard with core rules, Enforcement checks, Quantified bars, a Failure taxonomy, Edge cases and non-goals, and one Worked example. The three flag classes, the marker method, and the self-test bar (every planted drift caught, zero false positives) are stated as fixed requirements, not guidance.
