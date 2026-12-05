#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Deterministic: the same sentence every run.
Standard library only, no network, no input files.
"""

import os

REVIEW = (
    # One sentence, one fresh comic idea: haute cuisine transplanted to
    # the Moon, where the ritual is flawless and the substance is dust.
    # Room (silent crater), service (helmeted waiter), dishes (twelve
    # courses of grey dust under French names), bill (oxygen line item),
    # verdict (two stars) with the punchline landing on the last clause.
    "The crater dining room is silent, the helmeted waiter serves "
    "twelve courses of grey dust under French names, and the bill "
    "\u2014 \u00a3480, plus a line for the oxygen \u2014 earns the place "
    "two stars: one for the view of Earth, one for the nerve."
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
