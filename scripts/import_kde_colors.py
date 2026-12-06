#!/usr/bin/env python3
"""Import a KDE Plasma colour scheme into tokens/colors.json.

Usage:
  scripts/import_kde_colors.py dark  ~/.local/share/color-schemes/QuantumDark.colors
  scripts/import_kde_colors.py light ~/.local/share/color-schemes/QuantumLight.colors
  python3 scripts/generate.py

Mapping (KDE section/key -> brand token):
  bg      Colors:Window    BackgroundNormal
  surface Colors:View      BackgroundNormal
  fg      Colors:Window    ForegroundNormal
  muted   Colors:Window    ForegroundInactive
  core    Colors:Selection BackgroundNormal   (the scheme accent)
  token   Colors:View      ForegroundVisited  (secondary accent)
Override any mapping with --map token=Colors:View/ForegroundLink.

Prints WCAG contrast against bg and warns below 4.5:1 for text tokens and
3:1 for graphic tokens. Status: tested against a Breeze-format sample file.
"""
from __future__ import annotations

import argparse
import configparser
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "tokens" / "colors.json"

DEFAULT_MAP = {
    "bg": "Colors:Window/BackgroundNormal",
    "surface": "Colors:View/BackgroundNormal",
    "fg": "Colors:Window/ForegroundNormal",
    "muted": "Colors:Window/ForegroundInactive",
    "core": "Colors:Selection/BackgroundNormal",
    "token": "Colors:View/ForegroundVisited",
}
MIN_CONTRAST = {"fg": 4.5, "muted": 4.5, "core": 3.0, "token": 3.0}


def to_hex(value: str) -> str:
    r, g, b = (int(x) for x in value.split(",")[:3])
    return f"#{r:02X}{g:02X}{b:02X}"


def luminance(hex_: str) -> float:
    ch = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    ch = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("dark", "light"))
    ap.add_argument("scheme", type=Path)
    ap.add_argument("--map", action="append", default=[], metavar="TOKEN=Section/Key")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    mapping = dict(DEFAULT_MAP)
    for item in args.map:
        k, v = item.split("=", 1)
        mapping[k] = v

    cp = configparser.ConfigParser(interpolation=None)
    cp.optionxform = str  # KDE keys are case-sensitive
    cp.read(args.scheme)

    tokens = json.loads(TOKENS.read_text())
    resolved: dict[str, str] = {}
    for token, ref in mapping.items():
        section, key = ref.split("/", 1)
        resolved[token] = to_hex(cp[section][key])

    worst_ok = True
    for token, hex_ in resolved.items():
        line = f"{token:8} {hex_}"
        if token in MIN_CONTRAST:
            ratio = contrast(hex_, resolved["bg"])
            ok = ratio >= MIN_CONTRAST[token]
            worst_ok &= ok
            line += f"  {ratio:5.2f}:1 vs bg {'ok' if ok else 'BELOW ' + str(MIN_CONTRAST[token])}"
        print(line)

    if args.dry_run:
        return 0
    for token, hex_ in resolved.items():
        tokens[args.mode][token]["$value"] = hex_
    tokens["$description"] = tokens["$description"].split(" PROVISIONAL")[0]
    TOKENS.write_text(json.dumps(tokens, indent=2) + "\n")
    print(f"updated {TOKENS.relative_to(ROOT)} [{args.mode}]; now run scripts/generate.py")
    return 0 if worst_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
