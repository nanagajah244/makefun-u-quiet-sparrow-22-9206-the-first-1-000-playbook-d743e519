#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

Stdlib only. Deterministic: the same text is written on every run.
"""

import os

ENTRY = (
    "Sell a 5-day cold-email trial for $250, paid up front. "
    "Your AI agent does the work: it finds small businesses with no "
    "newsletter, drafts each pitch with one rewritten sample email, "
    "and sends 50 a day. "
    "Startup cost: $0 \u2014 free agent tools, a free email account, no ads. "
    "Days 1-2: send the first 100 pitches. "
    "Days 3-7: answer every reply the same day; the agent drafts the "
    "replies and the trial emails. "
    "The maths: 250 pitches, about 1 in 10 replies, about 1 in 6 of "
    "those buys \u2014 4 trials at $250 = $1,000. "
    "Aim for a fifth trial as buffer against fees and no-shows. "
    "Money lands by bank transfer or PayPal before each trial starts, "
    "so you are never chasing invoices. "
    "First action today: list 20 businesses in your town and let the "
    "agent draft the first pitch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
