<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="logo/svg/lockup-on-dark.svg">
    <img alt="Sovereign AI Workstation" src="logo/svg/lockup-on-light.svg" height="64">
  </picture>
</p>

# Sovereign AI Workstation: brand

Logo, colour tokens and usage rules for the Sovereign AI Workstation programme (`quantum`). Every asset is generated from one token file, so the brand can't drift from the Quantum Light/Dark desktop theme.

> **Status: provisional palette.** `tokens/colors.json` approximates Quantum Light/Dark. Import the real scheme before you use the assets anywhere public (see [Sync with the Quantum theme](#sync-with-the-quantum-theme)).

## The mark

| Element | Shape | Meaning |
|---|---|---|
| Boundary | Rounded square, open only at the top-right corner | The workstation perimeter. One opening is the gateway. |
| Core | Solid square inside the boundary | Local, owned compute: private and bulk work stays here |
| Tokens | Three shrinking squares leaving through the gap | Tokenized egress to frontier cloud models, only through the gateway |

Rationale and the rejected alternatives are in [ADR 0001](docs/adr/0001-logo-concept.md).

## Layout

```
tokens/colors.json          source of truth (W3C Design Tokens), dark + light
tokens/colors.css           generated CSS custom properties (--saw-*)
logo/svg/                   generated SVGs, wordmark outlined to paths
  mark-on-dark.svg          transparent, for dark backgrounds
  mark-on-light.svg         transparent, for light backgrounds
  mark-mono.svg             currentColor, for terminals, print, single-ink
  lockup-on-{dark,light,mono}.svg
  app-icon-{dark,light}.svg rounded tile, for launchers and .desktop files
  favicon.svg               follows prefers-color-scheme
scripts/generate.py         tokens -> SVG + CSS
scripts/import_kde_colors.py KDE .colors -> tokens
scripts/build.sh            SVG -> dist/ (PNG sizes, favicon.ico, social preview)
docs/brand-guidelines.md    usage rules
docs/adr/                   design decisions
```

## Build

```bash
python3 scripts/generate.py   # needs fontTools and Inter (fc-match Inter)
bash scripts/build.sh         # needs rsvg-convert and ImageMagick; output in dist/ (gitignored)
```

CI (`.github/workflows/build.yml`) regenerates the SVGs, fails if the committed files drift from the tokens, and publishes `dist/` as the `brand-assets` build artifact. Lockups are left out of the drift check because their outlined text depends on the installed Inter version.

## Sync with the Quantum theme

```bash
scripts/import_kde_colors.py dark  ~/.local/share/color-schemes/QuantumDark.colors  --dry-run
scripts/import_kde_colors.py dark  ~/.local/share/color-schemes/QuantumDark.colors
scripts/import_kde_colors.py light ~/.local/share/color-schemes/QuantumLight.colors
python3 scripts/generate.py && bash scripts/build.sh
```

The script reports WCAG contrast against `bg` and exits with code 2 if a token falls below 4.5:1 (text) or 3:1 (graphics). Adjust the file names to match your scheme. The mapping from KDE keys to tokens is documented in the script header.

## Licence

The scripts are MIT. The logo and wordmark are © Valdemar Lemche, all rights reserved. Inter is used under the SIL Open Font Licence 1.1.
