"""Build all 44 native editable SVGs for Lecture 55 (visual-teaching pilot)."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import common as M  # noqa: E402
from part1_hld_intuition import build_part1  # noqa: E402
from part2_hld_p3384 import build_part2  # noqa: E402
from part3_dsu_on_tree import build_part3  # noqa: E402
from part4_practice_summary import build_part4  # noqa: E402


def main() -> None:
    M.OUT.mkdir(parents=True, exist_ok=True)
    for old in M.OUT.glob("*.svg"):
        old.unlink()
    build_part1()
    build_part2()
    build_part3()
    build_part4()
    count = len(list(M.OUT.glob("*.svg")))
    print(f"Generated {count} SVG slides in {M.OUT}")
    assert count == M.TOTAL, f"Expected {M.TOTAL}, got {count}"


if __name__ == "__main__":
    main()
