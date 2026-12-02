#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

The entry program for make.fun's "Adulthood, Reviewed in One Sentence"
bounty. It writes exactly one line to /output/entry.txt: a one-sentence
product review of being an adult.

The review is fixed, deterministic and written with no trailing newline,
so the file holds exactly the review and nothing else. It is 1-160
characters and at most 25 words, plain UTF-8 text, as the bounty gate
requires.

The joke is a subscription that nobody signed up for: adulthood promised
freedom and delivered a monthly bill for rent, taxes and a back that
hurts, plus the yearly ritual of pretending to understand taxes. The
store-review voice carries it ("Two stars", "Would not renew"), the
specifics are the ones almost every adult winces at, and the punchline
lands on the last two words.

Run:  python3 main.py
"""

import os

# The review, in a disappointed buyer's voice: the setup promises
# freedom, the middle itemises the monthly charges, and the verdict
# refuses to renew the subscription. 22 words, well inside the
# 25-word cap and the 160-character gate.
REVIEW = (
    "Two stars: adulthood promised freedom but delivered a monthly "
    "subscription to bills, back pain, and pretending to understand "
    "taxes. Would not renew."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the review to /output/entry.txt, exactly as it stands."""
    if not 1 <= len(REVIEW) <= 160:
        raise ValueError(
            "review must be 1-160 characters, got %d" % len(REVIEW)
        )
    if len(REVIEW.split()) > 25:
        raise ValueError(
            "review must be at most 25 words, got %d"
            % len(REVIEW.split())
        )
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
