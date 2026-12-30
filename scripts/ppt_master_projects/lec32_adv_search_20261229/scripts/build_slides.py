"""Entry point to build all 48 native SVG slides for Lecture 32."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from common_lec32 import OUT, TOTAL  # noqa: E402
from slides_part1 import build_part1  # noqa: E402
from slides_part2 import build_part2  # noqa: E402
from slides_part3 import build_part3  # noqa: E402


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # Remove any stale SVGs from earlier runs
    for old in OUT.glob("*.svg"):
        old.unlink()
    build_part1()
    build_part2()
    build_part3()
    svgs = sorted(OUT.glob("*.svg"))
    print(f"Generated {len(svgs)} / {TOTAL} SVGs in {OUT}")
    assert len(svgs) == TOTAL, f"Expected {TOTAL} SVGs, got {len(svgs)}"


if __name__ == "__main__":
    main()
