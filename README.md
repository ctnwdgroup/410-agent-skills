# How we run the agents

Four skills from a working agent fleet, published because each one solves a problem we could not find solved anywhere else.

We run agents on real operations at a small company: sales, support, research, quality. These are the disciplines that keep them honest. Every skill here exists because something went wrong, more than once, and we wrote the rule that stops it happening a third time. Each one ships with the machinery that enforces it: the check that proves the rule ran, the numbers it runs at, the failure modes it was built from, and the edges where it stops applying. A rule without a check is a poster. These are not posters.

## The four

**certainty_drift** — When an agent drafts in the owner's voice, the facts survive the draft and the confidence quietly changes: an "I think" comes back as a flat claim, a hard commitment comes back softened. This skill grades drafts against the source words and flags invented certainty, with a checker that has to pass its own self-test before it runs on real drafts.

**escape_brake** — A defect found after a gate passed it is an escape, and it is charged to the stage that should have caught it. That stage's inspection depth rises automatically, by arithmetic, and stays raised until it runs a clean window. No meeting, no discretion, no forgetting. The ledger is append-only, so the count can always be reproduced.

**break_it_rotation** — Your own operation gets attacked on a schedule, by lanes whose only job is to break it. Every break pairs with a cure, and a cure counts for nothing until an independent retest passes on it. A patch landing is not a fix. Fixtures bank permanently, counter-metrics run every tick, and silence from a lane past its window is treated as an escalation, not as patience.

**decision_shelf** — Decision queues collect questions. This is the discipline behind one: what is allowed to become a question at all, why a settled question cannot reopen without new evidence, and why a ruling does not count as applied until the next action is already moving. The owner rules in seconds, and nothing he ruled ever gets asked twice.

## What's not here

The playbook. The customer work, the pricing, the answer banks, the filings. Method is public because method is worthless without the operating record behind it, and the record stays home.

## Using them

Each skill is a folder with a SKILL.md and a skill.yaml. Copy a folder into any agent setup that reads the Agent Skills format, or just read the method and steal the parts that fit how you run.

Everything here is ours, written from our own operations. If one of these saves you from a mistake we have already made, it did its job.
