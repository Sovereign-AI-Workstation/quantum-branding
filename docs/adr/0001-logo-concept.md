---
type: adr
subject: Sovereign AI Workstation
artifact: ADR-0001
status: proposed
owner: Valdemar Lemche
concepts: [brand, logo, gateway, tokenization]
tags: [sovereign-ai-workstation, brand, adr]
sources: [docs/brand-guidelines.md]
date: 2026-12-05
---

# ADR 0001: Logo concept "single gate"

## Status

Proposed

## Context

The programme moves knowledge work onto a hybrid footing. Private and bulk work runs on a locally owned host. Frontier cloud models are reached only through the gateway, with tokenization enforced. The brand has to:

- carry that architecture. Its main invariant is that egress happens through one gateway and only as surrogates.
- sit natively on the Quantum Light/Dark KDE theme.
- stay legible from 16 px (favicons on Caddy-served UIs) up to 1280 × 640 (social preview).
- reproduce in one ink, for terminal banners and print.
- avoid overclaiming. The Architecture Review records open gaps, for example loopback reachability of Ollama and LM Studio.

## Decision

Use the **single-gate** mark:

- a rounded-square boundary with exactly one opening, at the top-right corner
- a solid core square inside it
- three shrinking token squares leaving through the opening

Put it next to an Inter two-line wordmark ("Sovereign AI" / "WORKSTATION"). Generate all assets from `tokens/colors.json`.

## Alternatives considered

| Option | Pros | Cons |
|---|---|---|
| **Single gate (chosen)** | Encodes the egress invariant directly. Geometric, so it works in mono and at 16 px. The two accent colours double as diagram semantics (local vs tokenized). | Abstract. The meaning needs one line of explanation the first time someone sees it. |
| Shield or padlock | Instantly reads as "secure" | Generic. It implies a completeness of protection that the Review doesn't support. It also clashes with the "loopback is not trusted" invariant. |
| Stylised GPU or chip | Ties the mark to the local hardware | Dates with the hardware (RX 7900 XTX). It shows nothing about the hybrid boundary. Looks like a vendor logo. |
| Monogram "S" | Compact, works as an icon | Carries no meaning. Hard to make distinctive. |

## Consequences

**Becomes easier**

- Diagrams. `core` (teal) and `token` (violet) give C4 and data-flow views a ready-made colour code for "stays local" and "crossed the gateway".
- Theme alignment. Re-importing the KDE schemes and regenerating updates every asset in one step, and CI catches drift.
- Small and single-ink use, because the mark is pure geometry and has no text.

**Becomes harder**

- The mark constrains the architecture's story. If a second sanctioned egress path is ever added (for example a direct provider integration), the logo will misrepresent the system and will need a new decision.
- The palette is provisional until the real Quantum values are imported. Assets made before then will need regenerating.
- The lockup depends on the version of Inter used to outline it, so CI can't verify lockups byte for byte.
