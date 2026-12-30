"""Build all 42 SVGs for Lecture 31 (Regret Greedy & Priority Queue)."""

from __future__ import annotations

from build_common import OUT, TOTAL
from build_part1 import build_part1
from build_part2 import build_part2


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    # Remove any stale pilot / previous SVGs before generating fresh set
    for old in OUT.glob("*.svg"):
        old.unlink()
    build_part1()
    build_part2()
    generated = sorted(OUT.glob("*.svg"))
    assert len(generated) == TOTAL, f"Expected {TOTAL} SVGs, got {len(generated)}"
    print(f"Generated {len(generated)} SVGs cleanly in {OUT}")


if __name__ == "__main__":
    main()
