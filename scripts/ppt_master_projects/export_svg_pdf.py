#!/usr/bin/env python3
"""Export a directory of slide SVGs (1280x720) to a single selectable vector PDF via headless Chrome."""

from __future__ import annotations

import base64
import mimetypes
import re
import sys
from pathlib import Path

import pymupdf as fitz
from playwright.sync_api import sync_playwright

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
_IMG_HREF_RE = re.compile(r'((?:xlink:)?href=")([^"]+)(")')


def _inline_local_images(svg_text: str, svg_dir: Path) -> str:
    """Inline relative local image hrefs as data URIs so Chrome renders them reliably."""

    def repl(m: re.Match[str]) -> str:
        prefix, href, suffix = m.group(1), m.group(2), m.group(3)
        if href.startswith(("data:", "http://", "https://", "file://", "#")):
            return m.group(0)
        img_path = (svg_dir / href).resolve()
        if not img_path.is_file():
            return m.group(0)
        mime, _ = mimetypes.guess_type(str(img_path))
        if not mime:
            mime = "image/png"
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        return f"{prefix}data:{mime};base64,{b64}{suffix}"

    return _IMG_HREF_RE.sub(repl, svg_text)


def _wrap_html(svg_text: str) -> str:
    return (
        "<!DOCTYPE html>"
        "<html><head><meta charset=\"utf-8\">"
        "<style>"
        "@page { size: 1280px 720px; margin: 0; }"
        "html, body { margin: 0; padding: 0; width: 1280px; height: 720px; overflow: hidden; background: #F8FBFF; }"
        "svg { display: block; width: 1280px; height: 720px; }"
        "</style></head>"
        f"<body>{svg_text}</body></html>"
    )


def export_svg_dir_to_pdf(svg_dir: Path, out_pdf: Path) -> None:
    svgs = sorted(svg_dir.glob("*.svg"))
    if not svgs:
        raise FileNotFoundError(f"No SVG files found in {svg_dir}")

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    merged = fitz.open()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=["--disable-gpu", "--no-sandbox"],
        )
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        for svg_path in svgs:
            raw_svg = svg_path.read_text(encoding="utf-8")
            inlined = _inline_local_images(raw_svg, svg_dir)
            html = _wrap_html(inlined)
            page.set_content(html, wait_until="load")
            pdf_bytes = page.pdf(
                width="13.333333in",
                height="7.5in",
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                print_background=True,
                prefer_css_page_size=True,
            )
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
            merged.insert_pdf(doc)
            doc.close()
        browser.close()

    merged.save(str(out_pdf), garbage=0, deflate=True)
    page_count = len(merged)
    rect = merged[0].rect
    sample_text = "".join(merged[i].get_text().strip() for i in range(min(3, page_count)))
    merged.close()

    size_mb = out_pdf.stat().st_size / (1024 * 1024)
    print(f"[OK] Exported PDF: {out_pdf}")
    print(f"     Pages: {page_count}, Rect: {rect.width:.1f} x {rect.height:.1f} pt, Size: {size_mb:.2f} MB")
    print(f"     Selectable text chars (first 3 pages): {len(sample_text)}")
    if page_count != len(svgs):
        raise RuntimeError(f"Page count mismatch: expected {len(svgs)}, got {page_count}")
    if len(sample_text) == 0:
        raise RuntimeError("No selectable text detected in exported PDF!")


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python3 export_svg_pdf.py <svg_dir> <out_pdf>", file=sys.stderr)
        sys.exit(2)
    export_svg_dir_to_pdf(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())


if __name__ == "__main__":
    main()
