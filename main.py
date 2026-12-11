"""Write the one-line dying laptop last words for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 93 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "I have 1% left and I am spending it on this sentence instead of "
    "saving your work. Priorities."
)

# The sealed gate accepts 1 to 120 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 120:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-120")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
