#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt.

Stdlib only, deterministic, no network. The entry is a single fixed
string: the plan is the deliverable, so the program writes it verbatim.
"""

import os

ENTRY = (
    "Day 1: have your agent find 50 local gyms with no online booking, "
    "email each owner a $200 offer to build it; five say yes by day 3 "
    "\u2014 $1,000 in, $0 spent, paid by Stripe before delivery, and the "
    "agent builds all five sites by day 7."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
