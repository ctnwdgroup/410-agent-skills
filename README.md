# How we run the agents

Four skills from the agent fleet we run at a small company, on sales, support, research and quality work. Each one exists because something went wrong more than once, and we wrote down the rule that stops it.

Each skill states its rule, the checks that show the rule ran, the numbers it runs at, the failures it was built from, and where it stops applying. certainty-drift also ships its checker as a runnable script with a self-test. The other three specify their checks in the text, for you to build in your own setup.

## The four

**certainty-drift**: when an agent drafts in someone's voice, the facts can survive while the confidence changes. An "I think" comes back as a flat claim; a firm commitment comes back softened. This skill compares drafts with the source words and flags those changes. It ships `check_certainty_drift.py`, a word-matching checker (Python 3, nothing else needed) that has to pass its own self-test before it runs on drafts. Its known limits are listed in the skill.

**escape-brake**: a defect found after a gate passed it is an escape, charged to the stage that should have caught it. That stage's inspection depth rises by fixed arithmetic and stays raised until it runs a clean window. The ledger is append-only, so the count can always be reproduced.

**break-it-rotation**: your own operation gets attacked on a schedule, by lanes whose only job is to break it. Every break pairs with a cure, and a cure counts for nothing until an independent retest passes on it. A patch landing is not a fix.

**decision-shelf**: the discipline behind a queue of decisions for a human: what may become a question at all, why a settled question cannot reopen without new evidence, and why a ruling does not count as applied until the next action is already moving.

## What's not here

The playbook: the customer work, the pricing, the answer banks, the filings. The method is published; the operating record behind it stays home.

## Using them

Each skill is a folder with a SKILL.md in the [Agent Skills](https://github.com/agentskills/agentskills) format. Copy a folder into any agent setup that reads the format, or read the method and take the parts that fit how you run.

## Credits

The skills were written here, from our own operations. Where someone else's work seeded an idea or covers the same ground, the skill names it in a Related work section: hedge detection research and TJ Robertson's writing in certainty-drift, acceptance sampling and controlled shipping in escape-brake, red-team and chaos testing in break-it-rotation, and architecture decision records in decision-shelf.

## License

MIT. See LICENSE.
