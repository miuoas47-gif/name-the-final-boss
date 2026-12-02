#!/usr/bin/env python3
"""Name the Final Boss -- make.fun entry (program/v1).

Writes the entry's one text, the name of a video game's final boss,
to <output dir>/entry.txt.

The name is "The Fifth Rider". The apocalypse rides out with four
horsemen -- Conquest, War, Famine, Death -- so the last encounter of
the game, the one that comes after the end itself, is the fifth rider:
the figure no prophecy counted, riding in once the other four have
finished. It is a name, one to three words and nothing else, that
sounds like a final boss when said aloud, sticks in the head, and
hints at a scale beyond the end without explaining itself.

The program is deterministic by design: a fixed name, no clock, no
randomness, no network, no input. It reads nothing but the output
directory from the environment and writes exactly one file, so two
runs produce byte-identical output.
"""

import os
import sys

BOSS_NAME = "The Fifth Rider"
OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
