---
type: guideline
subject: Sovereign AI Workstation
artifact: brand-guidelines
status: draft
owner: Valdemar Lemche
concepts: [brand, logo, colour tokens, typography]
tags: [sovereign-ai-workstation, brand]
sources: [tokens/colors.json, docs/adr/0001-logo-concept.md]
date: 2026-12-05
---

# Brand guidelines

## 1. Name

| Use | Form |
|---|---|
| Full name, first mention | Sovereign AI Workstation |
| Short form | SAW |
| The host | `quantum` (lowercase, code formatting) |
| Do not use | "Sovereign Workstation", "SAIW", "the Sovereign AI" |

## 2. Logo variants

| Variant | File | Use |
|---|---|---|
| Lockup, colour | `lockup-on-dark.svg`, `lockup-on-light.svg` | README headers, title slides, docs |
| Mark, colour | `mark-on-dark.svg`, `mark-on-light.svg` | Avatars, diagrams, tight spaces |
| Mono | `mark-mono.svg`, `lockup-mono.svg` | Terminal banners, single-ink print, watermarks. Inherits `currentColor`. |
| App icon | `app-icon-dark.svg`, `app-icon-light.svg` | `.desktop` launchers, Plasma panel, PWA manifests |
| Favicon | `favicon.svg`, `dist/ico/favicon.ico` | Caddy-served UIs (gateway, Structurizr, Niolesk) |

"on-dark" means the asset is meant to sit on a dark background. It does not describe the colour of the asset.

## 3. Clear space and minimum size

- **Clear space:** at least one core width (22/64 of the mark height) on every side.
- **Minimum size:** mark 16 px; lockup 32 px high. Below 24 px the smallest token square is less than 1 px, so use `favicon.svg`, which has a heavier boundary stroke.

## 4. Colour

Tokens live in `tokens/colors.json`. The CSS custom properties are `--saw-<token>`.

| Token | Role | Dark | Light | Contrast vs bg (dark / light) |
|---|---|---|---|---|
| `bg` | Canvas | `#0E1116` | `#F7F8FA` | — |
| `surface` | Panels | `#161B22` | `#FFFFFF` | — |
| `fg` | Text, boundary | `#E6EDF3` | `#0E1116` | 16.0 / 17.8 |
| `muted` | Secondary text | `#8B949E` | `#57606A` | 6.2 / 6.0 |
| `core` | Local compute, primary accent | `#3DD6D0` | `#0B7F7A` | 10.6 / 4.6 |
| `token` | Tokenized egress, secondary accent | `#9D8CFF` | `#5B47D6` | 6.9 / 6.0 |

The values are **provisional** until they are imported from the Quantum schemes. The contrast figures were computed with the WCAG 2.x relative-luminance formula.

**Semantic rule:** in diagrams and UIs, `core` (teal) marks anything that stays on the host. `token` (violet) marks anything that has crossed the gateway as surrogates. Don't use the two colours the other way round, and don't use them as decoration. This keeps C4 and data-flow diagrams readable at a glance.

## 5. Typography

| Role | Face | Weight |
|---|---|---|
| Headings, wordmark line 1 | Inter | SemiBold 600 |
| Wordmark line 2 | Inter, caps, tracking +0.2 em | Medium 500 |
| Body | Inter | Regular 400 |
| Code, hostnames, ports | JetBrains Mono (fallback: system monospace) | Regular 400 |

## 6. Don't

- Close the gap in the boundary or add a second opening. A single egress path is the point of the mark.
- Move the token squares inside the boundary, or reverse their direction.
- Swap the `core` and `token` colours.
- Re-typeset the wordmark from live text. Use the outlined SVGs.
- Add gradients, glows, shadows or outlines.
- Put the colour mark on a mid-tone or busy background. Use mono there.
- Use words like "bulletproof", "fully secured" or "zero-trust" in taglines, or other claims the architecture doesn't support yet.

## 7. Voice

Precise, plain and evidence-first. The brand describes a boundary, not a fortress. Say what stays local and what crosses the gateway, and leave it there.
