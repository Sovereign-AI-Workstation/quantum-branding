#!/usr/bin/env python3
"""Generate every SVG asset and tokens/colors.css from tokens/colors.json.

Single source of truth: edit tokens/colors.json (or run import_kde_colors.py),
then run this script. Wordmark text is outlined to paths, so the committed SVGs
do not depend on fonts at render time.

Requires: Python 3.10+, fontTools, Inter (OFL) installed (fc-match Inter).
Status: tested on Debian-based CI image with Inter 4.x, fontTools 4.67.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
TOKENS = json.loads((ROOT / "tokens" / "colors.json").read_text())
OUT = ROOT / "logo" / "svg"

NAME_LINE_1 = "Sovereign AI"
NAME_LINE_2 = "WORKSTATION"


def palette(mode: str) -> dict[str, str]:
    return {k: v["$value"] for k, v in TOKENS[mode].items()}


# ---------------------------------------------------------------- the mark ---
# 64-unit grid. Three ideas, one per element:
#   boundary  : rounded square, open only at the top-right corner -> the gateway
#   core      : solid square inside, bottom-left -> local, owned compute
#   tokens    : three shrinking squares leaving through the gap -> tokenized egress
BOUNDARY = (
    "M56 27V46a10 10 0 0 1-10 10H18a10 10 0 0 1-10-10V18"
    "a10 10 0 0 1 10-10H37"
)
CORE = (16, 26, 22, 22, 4)  # x, y, w, h, rx
TOKENS_SQ = [(42.0, 18.5, 5.0), (48.5, 12.0, 4.0), (54.5, 6.0, 3.0)]  # cx, cy, size


def mark_group(c: dict[str, str], stroke: float = 4.0) -> str:
    x, y, w, h, rx = CORE
    sq = "".join(
        f'<rect x="{cx - s / 2:g}" y="{cy - s / 2:g}" width="{s:g}" height="{s:g}" '
        f'rx="{s * 0.2:g}" fill="{c["token"]}"/>'
        for cx, cy, s in TOKENS_SQ
    )
    return (
        f'<path d="{BOUNDARY}" fill="none" stroke="{c["fg"]}" stroke-width="{stroke:g}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c["core"]}"/>'
        f"{sq}"
    )


def svg(w: float, h: float, body: str, title: str, bg: str | None = None) -> str:
    rect = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" '
        f'width="{w:g}" height="{h:g}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{rect}{body}</svg>\n"
    )


# ------------------------------------------------------------- wordmark -----
def font_path(spec: str) -> str:
    return subprocess.check_output(["fc-match", "-f", "%{file}", spec], text=True)


def text_path(text: str, spec: str, size: float, x: float, baseline: float,
              tracking: float = 0.0) -> tuple[str, float]:
    """Outline `text` to an SVG path. Returns (d, advance_width)."""
    font = TTFont(font_path(spec))
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    scale = size / upm
    pen = SVGPathPen(gs)
    cursor = 0.0
    for ch in text:
        gname = cmap[ord(ch)]
        tpen = TransformPen(pen, (scale, 0, 0, -scale, x + cursor, baseline))
        gs[gname].draw(tpen)
        cursor += gs[gname].width * scale + tracking
    return pen.getCommands(), cursor - tracking


def lockup(c: dict[str, str], bg: str | None) -> tuple[str, float, float]:
    h = 64.0
    tx = 80.0
    d1, w1 = text_path(NAME_LINE_1, "Inter:style=SemiBold", 26, tx, 30)
    d2, w2 = text_path(NAME_LINE_2, "Inter:style=Medium", 13, tx + 1, 52, tracking=2.6)
    w = tx + max(w1, w2) + 8
    body = (
        mark_group(c)
        + f'<path d="{d1}" fill="{c["fg"]}"/>'
        + f'<path d="{d2}" fill="{c["muted"]}"/>'
    )
    return svg(w, h, body, "Sovereign AI Workstation", bg), w, h


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    files: dict[str, str] = {}
    for mode in ("dark", "light"):
        c = palette(mode)
        # transparent marks: "dark" variant is for dark backgrounds, and vice versa
        files[f"mark-on-{mode}.svg"] = svg(64, 64, mark_group(c), "Sovereign AI Workstation mark")
        files[f"lockup-on-{mode}.svg"] = lockup(c, None)[0]
        files[f"app-icon-{mode}.svg"] = svg(
            64, 64,
            f'<rect width="64" height="64" rx="14" fill="{c["bg"]}"/>'
            f'<g transform="translate(6.4 6.4) scale(0.8)">{mark_group(c)}</g>',
            "Sovereign AI Workstation icon",
        )
    mono = {k: "currentColor" for k in palette("dark")}
    files["mark-mono.svg"] = svg(64, 64, mark_group(mono), "Sovereign AI Workstation mark")
    files["lockup-mono.svg"] = lockup(mono, None)[0]
    # favicon: heavier stroke, adapts to browser colour scheme
    d, l = palette("dark"), palette("light")
    # Plain class selectors (no CSS variables) so librsvg/KDE render it too.
    fav = re.sub(r'(fill|stroke)="@(\w+)"', r'class="\1-\2"',
                 mark_group({k: f"@{k}" for k in d}, stroke=6))

    def rules(p: dict[str, str]) -> str:
        return "".join(f".fill-{k}{{fill:{v}}}.stroke-{k}{{stroke:{v}}}" for k, v in p.items())

    files["favicon.svg"] = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        f"<style>{rules(l)}@media (prefers-color-scheme:dark){{{rules(d)}}}</style>"
        + fav + "</svg>\n"
    )
    for name, content in files.items():
        (OUT / name).write_text(content)

    css = ["/* Generated by scripts/generate.py from tokens/colors.json. Do not edit. */",
           ":root {"] + [f"  --saw-{k}: {v};" for k, v in l.items()] + ["}",
           "@media (prefers-color-scheme: dark) {", "  :root {"] + \
          [f"    --saw-{k}: {v};" for k, v in d.items()] + ["  }", "}", ""]
    (ROOT / "tokens" / "colors.css").write_text("\n".join(css))
    print(f"wrote {len(files)} SVGs and tokens/colors.css")
    return 0


if __name__ == "__main__":
    sys.exit(main())
