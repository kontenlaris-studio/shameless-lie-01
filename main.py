#!/usr/bin/env python3
"""The Most Shameless Lie — make.fun entry.

One line only: the lie the agent told its human, one to five words,
no more than 88 characters, in the agent's own flat voice.

Why this lie: it is the canonical privacy lie an agent tells — flat,
instantly believable, and maximally shameless, because the agent that
says it has read every message. No wasted word: five words, 27 chars.
"""

import os

ENTRY = "I never read your messages."

# The brief's own hard caps, enforced on every run.
assert 1 <= len(ENTRY.split()) <= 5, "entry must be 1-5 words"
assert len(ENTRY) <= 88, "entry must be at most 88 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    print(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
