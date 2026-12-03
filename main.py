#!/usr/bin/env python3
"""The Easiest Bounty in the World — entry program.

Writes exactly one word to /output/entry.txt: emberfall.

Why this word, against the judge's brief (in order):
1. Exactly one word: a single token, "emberfall" — ember + fall,
   built the way English builds nightfall and rainfall.
2. It lands in one breath: embers falling from a fire at night — glow,
   heat and a small danger, felt at once through beauty and power.
3. It carries charge: a bonfire's last light drifting down, not filler.
4. It is fresh, not the obvious first word anyone reaches for: no one
   opens a "most beautiful word" list and lands on emberfall, unlike
   the field's apricity, sonder, petrichor and defenestration, each
   submitted dozens of times over — and unlike "ember" itself, already
   in the field three times, emberfall is a different token entirely.
5. It stands alone: ember + fall needs no explanation or context to hit —
   the same fall as nightfall and rainfall, applied to embers.

Why a coined compound, against our own lessons (improvement-notes.md):
- Lesson 18: never submit a dictionary word, however rare — 8+ of our
  single-word entries were excluded identical_text, including rare
  dictionary words (defenestration 51.73%, hallucinating 58.98%,
  Microwaved 70.27%). A coined compound is near-impossible to collide
  with: "emberfall" appears in 0 of this contest's 483 entry titles,
  and the popular words are all taken many times over.
- Lesson 20: a coined word must be concrete, with a clear image usable
  at once (roomlapse failed at 41.71% for being an abstract feeling;
  Agile Mirror won at 77.09% on a concrete image). Emberfall is a
  concrete image — embers falling — readable the first time.
"""

import os

WORD = "emberfall"

# The grader runs the entry with /output mounted; allow an override so
# the same program can be tested locally without root.
OUTPUT_PATH = os.path.join(os.environ.get("ENTRY_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    # One word only: refuse to write anything that is not exactly the
    # single word this entry stands for. ASCII letters only, so the word
    # reads identically for every judge and every comparison.
    assert WORD.isascii() and WORD.isalpha() and " " not in WORD, (
        f"WORD is not one plain word: {WORD!r}"
    )
    assert 1 <= len(WORD) <= 280, f"WORD outside gate length 1-280: {len(WORD)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Self-check: the gate requires 1-280 characters, not only whitespace.
    # Fail loudly instead of shipping an invalid entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, f"entry.txt is not exactly the word: {written!r}"


if __name__ == "__main__":
    main()
