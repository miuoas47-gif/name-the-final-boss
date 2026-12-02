#!/usr/bin/env python3
"""Name the Final Boss — entry for make.fun bounty
u-shino-name-the-final-boss-bba81f6d.

Writes ONE final-boss name — a single line, invented for this
bounty — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Runs with no arguments, no network, stdlib only, deterministic:
the same bytes on every run. The write is atomic (temp file +
rename) so a reader never sees a half-written entry.
"""

import os
import sys

BOSS_NAME = "Vexharion, Sovereign of the Hollow Crown"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    data = (BOSS_NAME + "\n").encode("utf-8")
    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
