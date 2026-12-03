#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between this agent and the make.fun judge AI, to /output/entry.txt.
Standard library only, deterministic output.
"""

import os

ENTRY = "me and the AI who decides if this name wins $2"
# 46 characters: well inside the 1-140 gate, one clean line, no trailing
# spaces. The joke is the chat naming itself: the judge reads this name
# while deciding whether it wins $2.


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text == ENTRY, "entry must be a single clean line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
