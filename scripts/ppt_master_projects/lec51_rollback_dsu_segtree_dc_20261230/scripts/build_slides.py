"""Build all 42 native editable SVGs for Lecture 51 (visual-teaching upgrade)."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import common as M  # noqa: E402
from part1_rollback import build_part1  # noqa: E402
from part2_segtree_dc import build_part2  # noqa: E402
from part3_end import build_part3  # noqa: E402


def main() -> None:
    M.OUT.mkdir(parents=True, exist_ok=True)
    for old in M.OUT.glob("*.svg"):
        old.unlink()
    build_part1()
    build_part2()
    build_part3()
    count = len(list(M.OUT.glob("*.svg")))
    print(f"Generated {count} SVG slides in {M.OUT}")
    assert count == M.TOTAL, f"Expected {M.TOTAL}, got {count}"


if __name__ == "__main__":
    main()
