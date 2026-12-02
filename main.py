"""The Most Honest Warning Label for Humans.

Writes one original warning label for the box of a human being to
/output/entry.txt. Deterministic: no input, no randomness, no network
-- every run writes the exact same bytes.

The label is 22 words, 128 characters, one line.
"""

import os

LABEL = (
    "WARNING: Will open the fridge, find nothing, close it, and open "
    "it again five minutes later expecting new food to have appeared."
)

# Gate from the bounty: entry.txt must be 1-180 UTF-8 characters, one
# line, at most 25 words. Fail loudly here so a future edit to LABEL
# can never silently break it.
assert 1 <= len(LABEL) <= 180, f"entry label must be 1-180 chars, got {len(LABEL)}"
assert "\n" not in LABEL, "entry label must be a single line"
assert len(LABEL.split()) <= 25, f"entry label must be <= 25 words, got {len(LABEL.split())}"
assert LABEL.strip() != "", "entry label must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
