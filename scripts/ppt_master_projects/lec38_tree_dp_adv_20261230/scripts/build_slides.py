"""Build all 35 native editable SVGs for Lecture 38."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import common as M  # noqa: E402
from part1_reroot import build_part1  # noqa: E402
from part2_knapsack import build_part2  # noqa: E402
from part3_pseudotree_end import build_part3  # noqa: E402
from part_vis import build_vis  # noqa: E402


def main() -> None:
    M.OUT.mkdir(parents=True, exist_ok=True)
    for old in M.OUT.glob("*.svg"):
        old.unlink()
    build_part1()
    build_part2()
    build_part3()
    build_vis()
    count = len(list(M.OUT.glob("*.svg")))
    print(f"Generated {count} SVG slides in {M.OUT}")
    assert count == M.TOTAL, f"Expected {M.TOTAL}, got {count}"


if __name__ == "__main__":
    main()
