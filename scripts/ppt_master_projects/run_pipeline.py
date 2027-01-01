#!/usr/bin/env python3
"""One-command fail-fast build, quality check, export, normalize, verify (1-15), and PDF pipeline.

Usage:
    python3 scripts/ppt_master_projects/run_pipeline.py <project_dir> <out_stem>

Example:
    python3 scripts/ppt_master_projects/run_pipeline.py \
        scripts/ppt_master_projects/lec46_prob_expected_dp_20261230 \
        "46-概率论基础、期望DP与线性性神技"
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SKILL_SCRIPTS = Path("/Users/wuwei/.gemini/config/plugins/ppt-master/skills/ppt-master/scripts")
REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "docs" / "teaching" / "courseware"


def _run(cmd: list[str], label: str, *, quiet_ok: bool = False) -> None:
    res = subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[FAIL] {label}")
        if res.stdout:
            print(res.stdout[-2500:])
        if res.stderr:
            print(res.stderr[-2500:])
        sys.exit(res.returncode)
    if not quiet_ok:
        out = (res.stdout or "").strip()
        if out:
            print(out)


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python3 run_pipeline.py <project_dir> <out_stem>", file=sys.stderr)
        sys.exit(2)

    proj_dir = Path(sys.argv[1]).resolve()
    out_stem = sys.argv[2]
    svg_dir = proj_dir / "svg_output"
    build_py = proj_dir / "scripts" / "build_slides.py"
    pptx_path = OUT_DIR / f"{out_stem}.pptx"
    pdf_path = OUT_DIR / f"{out_stem}.pdf"

    if not build_py.is_file():
        print(f"[FAIL] Missing {build_py}", file=sys.stderr)
        sys.exit(2)

    # 1. Build SVGs
    _run(["python3", str(build_py)], "build_slides.py")

    # 2. Final ppt-master SVG quality receipt
    _run(
        [
            "python3",
            str(SKILL_SCRIPTS / "svg_quality_checker.py"),
            str(proj_dir),
            "--quick-generate",
            "--canonical-authoring",
            "--stage",
            "final",
            "--receipt",
            "json",
        ],
        "svg_quality_checker.py",
        quiet_ok=True,
    )

    # 3. Export native PPTX
    _run(
        [
            "python3",
            str(SKILL_SCRIPTS / "svg_to_pptx.py"),
            str(proj_dir),
            "--quick-generate",
            "-o",
            str(pptx_path),
        ],
        "svg_to_pptx.py",
        quiet_ok=True,
    )

    # 4. Normalize macOS fonts & OMML subscripts
    sys.path.insert(0, str(REPO_ROOT / "scripts" / "ppt_master_projects"))
    from cinnamo_svg import normalize_macos_pptx

    normalize_macos_pptx(pptx_path)
    print(f"[OK] Normalized PPTX: {pptx_path.name}")

    # 5. Automated Checks 1-15 (incl. OMML, banned glyphs, arrow geometry, overlap/containment)
    _run(
        [
            "python3",
            str(REPO_ROOT / "scripts" / "ppt_kit" / "verify.py"),
            str(pptx_path),
            "--svg-dir",
            str(svg_dir),
        ],
        "verify.py (Checks 1-15)",
    )

    # 6. Export vector PDF with offline KaTeX & strict scale >= 0.92 gate
    _run(
        [
            "python3",
            str(REPO_ROOT / "scripts" / "ppt_master_projects" / "export_svg_pdf.py"),
            str(svg_dir),
            str(pdf_path),
        ],
        "export_svg_pdf.py",
    )


if __name__ == "__main__":
    main()
