#!/usr/bin/env python3
"""Export a directory of slide SVGs (1280x720) to a single selectable vector PDF via headless Chrome.

Includes offline KaTeX vector rendering for:
- Block formulas: `<g data-pptx-replace-with="formula">`
- Inline formulas: `<tspan data-pptx-inline-formula="...">`
"""

from __future__ import annotations

import base64
import contextlib
import io
import mimetypes
import re
import shutil
import sys
import tempfile
from pathlib import Path

import pymupdf as fitz
from playwright.sync_api import sync_playwright

SKILL_SCRIPTS = Path("/Users/wuwei/.gemini/config/plugins/ppt-master/skills/ppt-master/scripts")
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

from resource_paths import icon_dir_for_svg  # noqa: E402
from svg_finalize.embed_icons import process_svg_file as embed_icons_in_file  # noqa: E402
from svg_to_pptx.geometry_properties import materialize_inline_geometry_in_file  # noqa: E402
from svg_to_pptx.use_expander import expand_local_use_references_in_file  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
PROJECTS_DIR = REPO_ROOT / "scripts" / "ppt_master_projects"
COURSEWARE_DIR = REPO_ROOT / "docs" / "teaching" / "courseware"

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
_IMG_HREF_RE = re.compile(r'((?:xlink:)?href=")([^"]+)(")')
_VENDOR_KATEX = Path(__file__).resolve().parent / "vendor" / "katex"
_KATEX_ASSETS_CACHE: tuple[str, str] | None = None


def _load_katex_assets() -> tuple[str, str]:
    """Load offline KaTeX CSS (with base64-inlined woff2 fonts) and JS once."""
    global _KATEX_ASSETS_CACHE
    if _KATEX_ASSETS_CACHE is not None:
        return _KATEX_ASSETS_CACHE
    css_path = _VENDOR_KATEX / "katex.min.css"
    js_path = _VENDOR_KATEX / "katex.min.js"
    if not css_path.is_file() or not js_path.is_file():
        raise FileNotFoundError(f"Offline KaTeX assets missing under {_VENDOR_KATEX}")
    css = css_path.read_text(encoding="utf-8")

    # Replace @font-face src lists with data-URI woff2 only so Chrome renders offline with zero errors
    def _src_repl(m: re.Match[str]) -> str:
        woff2 = m.group(1)
        fp = _VENDOR_KATEX / "fonts" / woff2
        if not fp.is_file():
            return m.group(0)
        b64 = base64.b64encode(fp.read_bytes()).decode("ascii")
        return f'src:url(data:font/woff2;base64,{b64}) format("woff2")'

    css = re.sub(r'src:url\(fonts/([^)]+\.woff2)\)[^;}]*', _src_repl, css)
    js = js_path.read_text(encoding="utf-8")
    _KATEX_ASSETS_CACHE = (css, js)
    return _KATEX_ASSETS_CACHE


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


_KATEX_RENDER_JS = r"""
(function() {
  window.__katexErrors = [];

  // 0. Normalize SVG keyword sup/sub tspans to match PowerPoint (0.68x size + exact baseline shift)
  document.querySelectorAll('tspan[baseline-shift="super"], tspan[baseline-shift="sub"]').forEach(function(ts) {
    var kind = ts.getAttribute('baseline-shift');
    var fs = parseFloat(window.getComputedStyle(ts).fontSize || '18');
    if (!isFinite(fs) || fs <= 0) fs = 18;
    ts.setAttribute('font-size', (fs * 0.68).toFixed(2));
    ts.setAttribute('baseline-shift', (fs * (kind === 'super' ? 0.30 : -0.25)).toFixed(2) + 'px');
  });

  // 0b. Materialize SVG arrow markers and recess line shafts inside the arrowhead base (matching DrawingML)
  window.__arrowsFixed = 0;
  (function() {
    var SVG_NS = 'http://www.w3.org/2000/svg';
    function resolveMarker(val) {
      if (!val || val === 'none') return null;
      var m = String(val).match(/url\(\s*['"]?#([^'"\)\s]+)['"]?\s*\)/);
      if (!m) return null;
      var el = document.getElementById(m[1]);
      if (!el || el.tagName.toLowerCase() !== 'marker') return null;
      return el;
    }
    function parseMarker(marker, sw) {
      var vbStr = marker.getAttribute('viewBox');
      var vb = [0, 0, 10, 10];
      if (vbStr) {
        var parts = vbStr.trim().split(/[\s,]+/).map(parseFloat);
        if (parts.length === 4 && parts[2] > 0 && parts[3] > 0 && parts.every(isFinite)) vb = parts;
      }
      var refX = parseFloat(marker.getAttribute('refX') || '0');
      var refY = parseFloat(marker.getAttribute('refY') || '0');
      if (!isFinite(refX)) refX = 0;
      if (!isFinite(refY)) refY = 0;
      var mw = parseFloat(marker.getAttribute('markerWidth') || '3');
      var mh = parseFloat(marker.getAttribute('markerHeight') || '3');
      if (!isFinite(mw) || mw <= 0) mw = 3;
      if (!isFinite(mh) || mh <= 0) mh = 3;
      var units = marker.getAttribute('markerUnits') || 'strokeWidth';
      var orient = marker.getAttribute('orient') || 'auto';
      var arrowLen = (units === 'userSpaceOnUse') ? mw : (mw * sw);
      var arrowH = (units === 'userSpaceOnUse') ? mh : (mh * sw);
      var sx = arrowLen / vb[2];
      var sy = arrowH / vb[3];
      var baseFrac = 0.75;
      var inner = marker.innerHTML || '';
      if (marker.querySelector('circle')) {
        baseFrac = 0.50;
      } else if (/fill\s*=\s*['"]none['"]/i.test(inner)) {
        baseFrac = 0.15;
      } else if (/L\s*3\s+5/i.test(inner)) {
        baseFrac = 0.65;
      } else if (/M\s*0\s+5/i.test(inner)) {
        baseFrac = 0.50;
      }
      return { vb: vb, refX: refX, refY: refY, sx: sx, sy: sy, orient: orient, arrowLen: arrowLen, baseFrac: baseFrac };
    }
    function buildHeadGroup(el, marker, info, px, py, angDeg, alpha) {
      var g = document.createElementNS(SVG_NS, 'g');
      var elTf = (el.getAttribute('transform') || '').trim();
      var tf = (elTf ? elTf + ' ' : '') +
        'translate(' + px.toFixed(3) + ',' + py.toFixed(3) + ') ' +
        'rotate(' + angDeg.toFixed(3) + ') ' +
        'scale(' + info.sx.toFixed(5) + ',' + info.sy.toFixed(5) + ') ' +
        'translate(' + (-info.refX).toFixed(3) + ',' + (-info.refY).toFixed(3) + ')';
      g.setAttribute('transform', tf);
      g.setAttribute('stroke', 'none');
      if (alpha < 0.999) g.setAttribute('opacity', alpha.toFixed(3));
      var child = marker.firstChild;
      while (child) {
        g.appendChild(child.cloneNode(true));
        child = child.nextSibling;
      }
      return g;
    }

    var els = document.querySelectorAll(
      'line[marker-end], line[marker-start], path[marker-end], path[marker-start], polyline[marker-end], polyline[marker-start]'
    );
    els.forEach(function(el) {
      try {
        var cs = window.getComputedStyle(el);
        if (cs.visibility === 'hidden' || cs.display === 'none' || el.getAttribute('visibility') === 'hidden') return;
        if (typeof el.getTotalLength !== 'function') return;
        var L = el.getTotalLength();
        if (!isFinite(L) || L <= 0.1) return;

        var mEnd = resolveMarker(el.getAttribute('marker-end') || cs.markerEnd);
        var mStart = resolveMarker(el.getAttribute('marker-start') || cs.markerStart);
        if (!mEnd && !mStart) return;

        var sw = parseFloat(cs.strokeWidth || el.getAttribute('stroke-width') || '1');
        if (!isFinite(sw) || sw <= 0) sw = 1;
        var linecap = (cs.strokeLinecap || el.getAttribute('stroke-linecap') || 'butt').toLowerCase();
        var capPad = (linecap === 'round' || linecap === 'square') ? sw * 0.5 : 0;

        var op = parseFloat(el.getAttribute('opacity'));
        var sop = parseFloat(el.getAttribute('stroke-opacity'));
        var alpha = (isFinite(op) ? op : 1) * (isFinite(sop) ? sop : 1);

        var recessEnd = 0;
        var recessStart = 0;
        var endInfo = null;
        var startInfo = null;
        if (mEnd) {
          endInfo = parseMarker(mEnd, sw);
          if (endInfo.refX > endInfo.vb[0] + endInfo.vb[2] * 0.5) {
            recessEnd = Math.min(endInfo.arrowLen * (capPad > 0 ? 1.0 : 0.90), endInfo.arrowLen * endInfo.baseFrac + capPad);
          }
        }
        if (mStart) {
          startInfo = parseMarker(mStart, sw);
          recessStart = Math.min(startInfo.arrowLen * (capPad > 0 ? 1.0 : 0.90), startInfo.arrowLen * startInfo.baseFrac + capPad);
        }
        var maxRecess = Math.max(0, L - 0.5);
        if (recessStart + recessEnd > maxRecess) {
          var scaleR = maxRecess / (recessStart + recessEnd);
          recessStart *= scaleR;
          recessEnd *= scaleR;
        }

        var delta = Math.min(1.5, Math.max(0.1, L * 0.05));
        var inserted = [];
        if (mEnd && endInfo) {
          var pEnd = el.getPointAtLength(L);
          var pPrev = el.getPointAtLength(Math.max(0, L - delta));
          var angEnd = Math.atan2(pEnd.y - pPrev.y, pEnd.x - pPrev.x) * 180 / Math.PI;
          if (!isNaN(parseFloat(endInfo.orient))) angEnd = parseFloat(endInfo.orient);
          inserted.push(buildHeadGroup(el, mEnd, endInfo, pEnd.x, pEnd.y, angEnd, alpha));
        }
        if (mStart && startInfo) {
          var pStart = el.getPointAtLength(0);
          var pNext = el.getPointAtLength(Math.min(L, delta));
          var angStart = Math.atan2(pNext.y - pStart.y, pNext.x - pStart.x) * 180 / Math.PI;
          if (startInfo.orient === 'auto-start-reverse') angStart += 180;
          else if (!isNaN(parseFloat(startInfo.orient))) angStart = parseFloat(startInfo.orient);
          inserted.push(buildHeadGroup(el, mStart, startInfo, pStart.x, pStart.y, angStart, alpha));
        }

        var parent = el.parentNode;
        for (var i = inserted.length - 1; i >= 0; i--) {
          parent.insertBefore(inserted[i], el.nextSibling);
        }

        el.removeAttribute('marker-end');
        el.removeAttribute('marker-start');
        el.style.markerEnd = 'none';
        el.style.markerStart = 'none';

        var tag = el.tagName.toLowerCase();
        if (tag === 'line') {
          var x1 = parseFloat(el.getAttribute('x1') || '0');
          var y1 = parseFloat(el.getAttribute('y1') || '0');
          var x2 = parseFloat(el.getAttribute('x2') || '0');
          var y2 = parseFloat(el.getAttribute('y2') || '0');
          var dx = x2 - x1;
          var dy = y2 - y1;
          var len = Math.hypot(dx, dy);
          if (len > 0.1) {
            var ux = dx / len;
            var uy = dy / len;
            if (recessStart > 0) {
              el.setAttribute('x1', (x1 + ux * recessStart).toFixed(3));
              el.setAttribute('y1', (y1 + uy * recessStart).toFixed(3));
            }
            if (recessEnd > 0) {
              el.setAttribute('x2', (x2 - ux * recessEnd).toFixed(3));
              el.setAttribute('y2', (y2 - uy * recessEnd).toFixed(3));
            }
          }
        } else {
          var rawDash = (el.getAttribute('stroke-dasharray') || cs.strokeDasharray || '').trim();
          var visibleEnd = Math.max(recessStart + 0.5, L - recessEnd);
          var hideGap = (L + 100).toFixed(1);
          if (!rawDash || rawDash === 'none') {
            el.setAttribute('stroke-dasharray', (visibleEnd - recessStart).toFixed(3) + ' ' + hideGap);
            el.setAttribute('stroke-dashoffset', recessStart > 0 ? (-recessStart).toFixed(3) : '0');
          } else {
            var pat = rawDash.split(/[\s,]+/).map(parseFloat).filter(function(v) { return isFinite(v) && v >= 0; });
            if (pat.length === 0 || pat.every(function(v) { return v === 0; })) {
              el.setAttribute('stroke-dasharray', (visibleEnd - recessStart).toFixed(3) + ' ' + hideGap);
              el.setAttribute('stroke-dashoffset', recessStart > 0 ? (-recessStart).toFixed(3) : '0');
            } else {
              if (pat.length % 2 === 1) pat = pat.concat(pat);
              var segs = [];
              var pos = 0;
              var pi = 0;
              var isDash = true;
              if (recessStart > 0) {
                segs.push('0', recessStart.toFixed(3));
              }
              while (pos < visibleEnd - 0.01 && segs.length < 2000) {
                var step = pat[pi % pat.length];
                pi++;
                var nextPos = pos + step;
                if (nextPos <= recessStart) {
                  pos = nextPos;
                  isDash = !isDash;
                  continue;
                }
                var a = Math.max(pos, recessStart);
                var b = Math.min(nextPos, visibleEnd);
                var segLen = b - a;
                if (segLen > 0) {
                  if (isDash) {
                    segs.push(segLen.toFixed(3));
                  } else {
                    if (segs.length % 2 === 0) segs.push('0');
                    segs.push(segLen.toFixed(3));
                  }
                }
                pos = nextPos;
                isDash = !isDash;
              }
              if (segs.length % 2 === 1) segs.push(hideGap);
              else segs.push('0', hideGap);
              el.setAttribute('stroke-dasharray', segs.join(' '));
              el.setAttribute('stroke-dashoffset', '0');
            }
          }
        }
        window.__arrowsFixed += 1;
      } catch (err) {
        window.__katexErrors.push('Arrow fix: ' + err.message);
      }
    });
  })();

  var layer = document.getElementById('katex-layer');
  if (!layer || typeof katex === 'undefined') {
    window.__katexErrors.push('KaTeX runtime not loaded');
    return;
  }

  // 1. Block formulas: <g data-pptx-replace-with="formula">
  var blocks = document.querySelectorAll('g[data-pptx-replace-with="formula"]');
  blocks.forEach(function(g) {
    try {
      var metaEl = g.querySelector('metadata[type="application/json"]');
      if (!metaEl) {
        window.__katexErrors.push('Missing metadata JSON in formula ' + (g.id || ''));
        return;
      }
      var meta = JSON.parse(metaEl.textContent.trim());
      var x = parseFloat(g.getAttribute('data-pptx-x') || '0');
      var y = parseFloat(g.getAttribute('data-pptx-y') || '0');
      var w = parseFloat(g.getAttribute('data-pptx-width') || '100');
      var h = parseFloat(g.getAttribute('data-pptx-height') || '40');
      var align = (meta.align || 'center').toLowerCase();
      var justify = align === 'left' ? 'flex-start' : (align === 'right' ? 'flex-end' : 'center');

      // Hide flat fallback SVG preview inside this formula group
      g.querySelectorAll('text').forEach(function(t) { t.style.visibility = 'hidden'; });

      var box = document.createElement('div');
      box.style.position = 'absolute';
      box.style.left = x + 'px';
      box.style.top = y + 'px';
      box.style.width = w + 'px';
      box.style.height = h + 'px';
      box.style.display = 'flex';
      box.style.alignItems = 'center';
      box.style.justifyContent = justify;
      box.style.overflow = 'visible';
      box.style.color = meta.color || '#1B3550';
      box.style.fontSize = (meta.font_size || 24) + 'px';
      box.style.lineHeight = '1.2';

      var inner = document.createElement('div');
      inner.style.display = 'inline-block';
      inner.style.transformOrigin = align === 'left' ? 'left center' : (align === 'right' ? 'right center' : 'center center');
      katex.render(meta.latex, inner, { displayMode: true, throwOnError: true, strict: false });
      box.appendChild(inner);
      layer.appendChild(box);

      // Gentle downscale only if KaTeX rendered box exceeds container; fail-fast below minScale
      var minScale = (typeof window.__katexMinScale === 'number') ? window.__katexMinScale : 0.92;
      var rect = inner.getBoundingClientRect();
      var sx = w > 0 && rect.width > w - 10 ? (w - 10) / rect.width : 1;
      var sy = h > 0 && rect.height > h - 2 ? (h - 2) / rect.height : 1;
      var s = Math.min(1, sx, sy);
      if (s < minScale) {
        window.__katexErrors.push(
          'Block formula overflow ' + (g.id || '') + ': rendered ' +
          Math.round(rect.width) + 'x' + Math.round(rect.height) +
          ' > box ' + w + 'x' + h + ' (scale=' + s.toFixed(2) + ')'
        );
      } else if (s < 0.995) {
        inner.style.transform = 'scale(' + s.toFixed(4) + ')';
      }
    } catch (err) {
      window.__katexErrors.push('Block formula ' + (g.id || '') + ': ' + err.message);
    }
  });

  // 2. Inline formulas: <tspan data-pptx-inline-formula="...">
  var inlines = document.querySelectorAll('tspan[data-pptx-inline-formula]');
  inlines.forEach(function(ts) {
    try {
      var latex = ts.getAttribute('data-pptx-inline-formula');
      var rect = ts.getBoundingClientRect();
      var cs = window.getComputedStyle(ts);
      var fsize = parseFloat(cs.fontSize || '18');
      var color = cs.fill && cs.fill !== 'none' ? cs.fill : '#1B3550';
      ts.setAttribute('fill-opacity', '0');

      var sp = document.createElement('span');
      sp.style.position = 'absolute';
      sp.style.left = rect.left + 'px';
      sp.style.top = (rect.top + rect.height / 2) + 'px';
      sp.style.transform = 'translateY(-50%)';
      sp.style.color = color;
      sp.style.fontSize = fsize + 'px';
      sp.style.whiteSpace = 'nowrap';
      katex.render(latex, sp, { displayMode: false, throwOnError: true, strict: false });
      layer.appendChild(sp);
    } catch (err) {
      window.__katexErrors.push('Inline formula: ' + err.message);
    }
  });
})();
"""


def _wrap_html(svg_text: str, min_scale: float = 0.92) -> str:
    katex_css, katex_js = _load_katex_assets()
    return (
        "<!DOCTYPE html>"
        '<html><head><meta charset="utf-8">'
        f"<style>{katex_css}</style>"
        "<style>"
        "@page { size: 1280px 720px; margin: 0; }"
        "html, body { position: relative; margin: 0; padding: 0; width: 1280px; height: 720px; overflow: hidden; background: #F8FBFF; }"
        "svg { display: block; width: 1280px; height: 720px; }"
        "#katex-layer { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }"
        ".katex-display { margin: 0 !important; }"
        ".katex { color: inherit; }"
        "</style></head>"
        f'<body>{svg_text}<div id="katex-layer"></div>'
        f"<script>window.__katexMinScale = {min_scale};</script>"
        f"<script>{katex_js}</script>"
        f"<script>{_KATEX_RENDER_JS}</script>"
        "</body></html>"
    )


def _prepare_svg_for_browser(svg_path: Path) -> tuple[str, int]:
    """Expand <use data-icon>, local <use>, and inline geometry on a temp copy, then inline local images."""
    raw_svg = svg_path.read_text(encoding="utf-8")
    n_icons = 0
    icons_dir = icon_dir_for_svg(svg_path)
    with tempfile.TemporaryDirectory() as td:
        tmp_svg = Path(td) / svg_path.name
        shutil.copy2(svg_path, tmp_svg)
        if "data-icon=" in raw_svg:
            with contextlib.redirect_stdout(io.StringIO()):
                n_icons = embed_icons_in_file(tmp_svg, icons_dir, dry_run=False, verbose=False)
        with contextlib.redirect_stdout(io.StringIO()):
            expand_local_use_references_in_file(tmp_svg)
            materialize_inline_geometry_in_file(tmp_svg)
        processed_svg = tmp_svg.read_text(encoding="utf-8")
    inlined = _inline_local_images(processed_svg, svg_path.parent)
    return inlined, n_icons


_BASELINE_PATCHED = False
_FONT_SIZE_ATTR_RE = re.compile(r'font-size="[^"]*"')


def _install_pptx_baseline_patch() -> None:
    """Emit SVG baseline-shift + 0.68x font-size scaling for DrawingML sup/sub runs (in-process)."""
    global _BASELINE_PATCHED
    if _BASELINE_PATCHED:
        return
    import pptx_to_svg.txbody_to_svg as tx_mod
    fmt_num = tx_mod.fmt_num

    orig_build_run = tx_mod._build_run
    orig_copy_run = tx_mod._copy_run
    orig_run_tspan_attrs = tx_mod._run_tspan_attrs

    def _patched_build_run(
        text,
        rpr,
        palette,
        theme_fonts,
        *,
        run_defaults,
        default_fill=tx_mod.DEFAULT_FILL_HEX,
        default_font_size_px=tx_mod.DEFAULT_FONT_SIZE_PX,
        id_prefix="txt",
        id_seq=None,
        hyperlink_resolver=None,
        strict=False,
        diagnostic_sink=None,
    ):
        run = orig_build_run(
            text,
            rpr,
            palette,
            theme_fonts,
            run_defaults=run_defaults,
            default_fill=default_fill,
            default_font_size_px=default_font_size_px,
            id_prefix=id_prefix,
            id_seq=id_seq,
            hyperlink_resolver=hyperlink_resolver,
            strict=strict,
            diagnostic_sink=diagnostic_sink,
        )
        raw_bl = tx_mod._attr_chain((rpr, *run_defaults), "baseline")
        try:
            bl = int(raw_bl) if raw_bl not in (None, "", "0") else 0
        except ValueError:
            bl = 0
        run._baseline_pct = bl / 1000.0
        return run

    def _patched_copy_run(run, *, text):
        copied = orig_copy_run(run, text=text)
        copied._baseline_pct = getattr(run, "_baseline_pct", 0.0)
        return copied

    def _patched_run_tspan_attrs(run):
        attrs = orig_run_tspan_attrs(run)
        bl_pct = getattr(run, "_baseline_pct", 0.0)
        if bl_pct:
            scaled = fmt_num(run.font_size_px * 0.68)
            shift = fmt_num(run.font_size_px * (bl_pct / 100.0))
            attrs = _FONT_SIZE_ATTR_RE.sub(f'font-size="{scaled}"', attrs, count=1)
            attrs += f' baseline-shift="{shift}px"'
        return attrs

    tx_mod._build_run = _patched_build_run
    tx_mod._copy_run = _patched_copy_run
    tx_mod._run_tspan_attrs = _patched_run_tspan_attrs
    _BASELINE_PATCHED = True


def _export_svgs_with_page(
    page,
    svg_items: list[tuple[str, str]],
    out_pdf: Path,
    *,
    min_scale: float = 0.92,
    icons_expanded_total: int = 0,
) -> tuple[int, int, int, int]:
    """Render (name, svg_text) items using an existing Playwright page and write out_pdf.

    Returns (page_count, katex_blocks_total, icons_expanded_total, sup_sub_total).
    """
    if not svg_items:
        raise FileNotFoundError(f"No SVG items to export for {out_pdf}")

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    merged = fitz.open()
    katex_blocks_total = 0
    sup_sub_total = 0
    arrows_fixed_total = 0

    for name, inlined in svg_items:
        sup_sub_total += inlined.count("baseline-shift=")
        html = _wrap_html(inlined, min_scale=min_scale)
        page.set_content(html, wait_until="load")
        page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
        unexpanded_icons = page.evaluate("() => document.querySelectorAll('use[data-icon]').length")
        if unexpanded_icons > 0:
            raise RuntimeError(
                f"Unexpanded <use data-icon> elements remain on {name}: {unexpanded_icons}"
            )
        errs = page.evaluate("() => window.__katexErrors || []")
        if errs:
            raise RuntimeError(f"KaTeX render error on {name}: {errs}")
        n_k = page.evaluate("() => document.querySelectorAll('#katex-layer .katex').length")
        katex_blocks_total += n_k
        arrows_fixed_total += page.evaluate("() => window.__arrowsFixed || 0")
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

    merged.save(str(out_pdf), garbage=0, deflate=True)
    page_count = len(merged)
    rect = merged[0].rect
    sample_text = "".join(merged[i].get_text().strip() for i in range(min(3, page_count)))
    merged.close()

    size_mb = out_pdf.stat().st_size / (1024 * 1024)
    print(f"[OK] Exported PDF: {out_pdf}")
    print(f"     Pages: {page_count}, Rect: {rect.width:.1f} x {rect.height:.1f} pt, Size: {size_mb:.2f} MB")
    extra = f", Sup/sub spans: {sup_sub_total}" if sup_sub_total else ""
    if arrows_fixed_total:
        extra += f", Arrows fixed: {arrows_fixed_total}"
    print(f"     Icons expanded: {icons_expanded_total}, KaTeX formulas rendered: {katex_blocks_total}{extra}")
    print(f"     Selectable text chars (first 3 pages): {len(sample_text)}")
    if page_count != len(svg_items):
        raise RuntimeError(f"Page count mismatch: expected {len(svg_items)}, got {page_count}")
    if len(sample_text) == 0:
        raise RuntimeError("No selectable text detected in exported PDF!")
    return page_count, katex_blocks_total, icons_expanded_total, sup_sub_total


def _export_one_with_page(page, svg_dir: Path, out_pdf: Path, min_scale: float = 0.92) -> tuple[int, int, int]:
    """Render all SVGs in svg_dir using an existing Playwright page and write out_pdf.

    Returns (page_count, katex_blocks_total, icons_expanded_total).
    """
    svgs = sorted(svg_dir.glob("*.svg"))
    if not svgs:
        raise FileNotFoundError(f"No SVG files found in {svg_dir}")

    svg_items: list[tuple[str, str]] = []
    icons_expanded_total = 0
    for svg_path in svgs:
        inlined, n_icons = _prepare_svg_for_browser(svg_path)
        icons_expanded_total += n_icons
        svg_items.append((svg_path.name, inlined))

    page_count, katex_blocks_total, icons_expanded_total, _ = _export_svgs_with_page(
        page, svg_items, out_pdf, min_scale=min_scale, icons_expanded_total=icons_expanded_total
    )
    return page_count, katex_blocks_total, icons_expanded_total


def export_batch(pairs: list[tuple[Path, Path]]) -> tuple[int, int, int]:
    """Export multiple (svg_dir, out_pdf) pairs reusing a single headless Chrome instance."""
    total_pages = 0
    total_katex = 0
    total_icons = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=["--disable-gpu", "--no-sandbox"],
        )
        try:
            page = browser.new_page(viewport={"width": 1280, "height": 720})
            for svg_dir, out_pdf in pairs:
                pages, katex, icons = _export_one_with_page(page, svg_dir, out_pdf)
                total_pages += pages
                total_katex += katex
                total_icons += icons
        finally:
            browser.close()
    return total_pages, total_katex, total_icons


def export_svg_dir_to_pdf(svg_dir: Path, out_pdf: Path) -> None:
    export_batch([(svg_dir, out_pdf)])


def _discover_all_projects() -> list[tuple[Path, Path]]:
    projs: dict[int, Path] = {}
    for p in sorted(PROJECTS_DIR.iterdir()):
        m = re.match(r"lec(\d+)_", p.name)
        if m and (p / "svg_output").is_dir():
            projs[int(m.group(1))] = p / "svg_output"
    pdfs: dict[int, Path] = {}
    for f in sorted(COURSEWARE_DIR.glob("*.pdf")):
        m = re.match(r"(\d+)-", f.name)
        if m:
            pdfs[int(m.group(1))] = f
    pairs: list[tuple[Path, Path]] = []
    for n in sorted(projs):
        if n not in pdfs:
            raise FileNotFoundError(f"No matching PDF in {COURSEWARE_DIR} for lecture {n:02d}")
        pairs.append((projs[n], pdfs[n]))
    return pairs


def export_pptx_batch(pairs: list[tuple[Path, Path]], min_scale: float = 0.70) -> tuple[int, int, int, int]:
    """Convert each .pptx to SVG in-process (with baseline sup/sub patch) and export via one shared Chrome."""
    _install_pptx_baseline_patch()
    from pptx_to_svg import convert_pptx_to_svg
    from pptx_to_svg.converter import ConvertOptions

    total_pages = 0
    total_katex = 0
    total_icons = 0
    total_supsub = 0
    opts = ConvertOptions(embed_images=True, inheritance_mode="flat")
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=["--disable-gpu", "--no-sandbox"],
        )
        try:
            page = browser.new_page(viewport={"width": 1280, "height": 720})
            for pptx_path, out_pdf in pairs:
                result = convert_pptx_to_svg(pptx_path, output_dir=None, options=opts)
                artifacts = getattr(result, "flat_slides", None) or getattr(result, "slides", [])
                svg_items = [(f"slide_{a.index:02d}.svg", a.svg) for a in artifacts]
                pages, katex, icons, supsub = _export_svgs_with_page(
                    page, svg_items, out_pdf, min_scale=min_scale, icons_expanded_total=0
                )
                total_pages += pages
                total_katex += katex
                total_icons += icons
                total_supsub += supsub
        finally:
            browser.close()
    return total_pages, total_katex, total_icons, total_supsub


def _discover_legacy_pptx() -> list[tuple[Path, Path]]:
    svg_nums: set[int] = set()
    for p in sorted(PROJECTS_DIR.iterdir()):
        m = re.match(r"lec(\d+)_", p.name)
        if m and (p / "svg_output").is_dir():
            svg_nums.add(int(m.group(1)))
    pairs: list[tuple[Path, Path]] = []
    for pptx in sorted(COURSEWARE_DIR.glob("*.pptx")):
        m = re.match(r"(\d+)-", pptx.name)
        if m and int(m.group(1)) in svg_nums:
            continue
        pairs.append((pptx, pptx.with_suffix(".pdf")))
    return pairs


def main() -> None:
    args = sys.argv[1:]
    if len(args) == 1 and args[0] == "--all-projects":
        pairs = _discover_all_projects()
        pages, katex, icons = export_batch(pairs)
        print(
            f"[BATCH OK] Projects: {len(pairs)}, Total pages: {pages}, "
            f"Total icons expanded: {icons}, Total KaTeX formulas: {katex}"
        )
        return
    if len(args) == 1 and args[0] == "--all-legacy-pptx":
        pairs = _discover_legacy_pptx()
        pages, katex, icons, supsub = export_pptx_batch(pairs, min_scale=0.70)
        print(
            f"[LEGACY PPTX BATCH OK] Decks: {len(pairs)}, Total pages: {pages}, "
            f"Total icons expanded: {icons}, Total KaTeX formulas: {katex}, Total sup/sub spans: {supsub}"
        )
        return
    if len(args) == 3 and args[0] == "--from-pptx":
        pages, katex, icons, supsub = export_pptx_batch(
            [(Path(args[1]).resolve(), Path(args[2]).resolve())], min_scale=0.70
        )
        print(
            f"[PPTX OK] Pages: {pages}, Icons expanded: {icons}, KaTeX formulas: {katex}, Sup/sub spans: {supsub}"
        )
        return
    if len(args) >= 3 and args[0] == "--batch" and (len(args) - 1) % 2 == 0:
        pairs = [
            (Path(args[i]).resolve(), Path(args[i + 1]).resolve())
            for i in range(1, len(args), 2)
        ]
        pages, katex, icons = export_batch(pairs)
        print(
            f"[BATCH OK] Projects: {len(pairs)}, Total pages: {pages}, "
            f"Total icons expanded: {icons}, Total KaTeX formulas: {katex}"
        )
        return
    if len(args) == 2:
        export_svg_dir_to_pdf(Path(args[0]).resolve(), Path(args[1]).resolve())
        return
    print(
        "Usage:\n"
        "  python3 export_svg_pdf.py <svg_dir> <out_pdf>\n"
        "  python3 export_svg_pdf.py --batch <svg_dir1> <out_pdf1> [<svg_dir2> <out_pdf2> ...]\n"
        "  python3 export_svg_pdf.py --all-projects\n"
        "  python3 export_svg_pdf.py --from-pptx <in.pptx> <out.pdf>\n"
        "  python3 export_svg_pdf.py --all-legacy-pptx",
        file=sys.stderr,
    )
    sys.exit(2)


if __name__ == "__main__":
    main()
