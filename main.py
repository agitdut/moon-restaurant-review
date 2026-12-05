#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Deterministic: the same sentence every run.
Standard library only, no network, no input files.
"""

import os

REVIEW = (
    # One sentence, one fresh comic idea: the coerced return. The critic
    # has already booked again -- not for the cooking, but because the
    # restaurant holds his spacesuit and the walk home has no air.
    # Room (hushed crater), service (helmeted waiter who never speaks),
    # dishes (grey dust under French names), verdict + ironic
    # recommendation, punchline landing on the final clause.
    "The crater dining room is hushed, the helmeted waiter never "
    "speaks, the food is grey dust under French names, and I have "
    "booked my return \u2014 not for the cooking, but because "
    "the cloakroom holds my spacesuit and the walk home has no air."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    assert text.strip() == text and text, "entry must not be only whitespace"
    os.makedirs(os.environ.get("OUTDIR", "/output"), exist_ok=True)
    out_path = os.path.join(os.environ.get("OUTDIR", "/output"), "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
