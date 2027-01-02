"""Build all 44 slides for Lecture 68 (计算几何I：精确整数向量、点线关系与极角排序)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from common import OUT, TOTAL  # noqa: E402
from part1 import build_part1  # noqa: E402
from part2 import build_part2  # noqa: E402
from part3 import build_part3  # noqa: E402
from part4 import build_part4  # noqa: E402


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    build_part1()
    build_part2()
    build_part3()
    build_part4()
    svgs = sorted(OUT.glob("*.svg"))
    print(f"[BUILD OK] Generated {len(svgs)} SVGs in {OUT}")
    assert len(svgs) == TOTAL, f"Expected {TOTAL} SVGs, got {len(svgs)}"


if __name__ == "__main__":
    main()
