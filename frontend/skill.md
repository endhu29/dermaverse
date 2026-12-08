---
name: dermaverse-frontend-design
description: Visual design instructions for the Dermaverse React frontend. Use when building or reshaping any UI in frontend/src.
source: Derived from anthropics/skills "frontend-design" (Apache-2.0).
---

# Dermaverse Frontend Design Skill

This is the design brief for every screen in `frontend/src`. It is intentionally specific to Dermaverse so the UI does not read as a generic AI-generated dashboard.

> **Current brief override (2026-12-01):** the product owner explicitly requires a premium skincare palette of **cream, beige, soft green, and white**, with beautiful cards, gradients, and subtle animations. Where the token table below proposes a cooler `chalk`/`iodine` palette, the explicit brief wins. The implemented Tailwind tokens are `cream`, `beige`, `sage`, `forest`, and `white`. All other principles — honest copy, restrained motion, accessibility, and no invented predictions — still apply.

## 1. Grounding: what this product actually is

- **Subject:** visible skin health — facial image analysis, skin type, acne / dark spots / pigmentation, and a skincare routine a person can actually follow.
- **Audience:** people who are curious but not clinically trained. They want clarity without alarm, and they are often looking at their own face in a private moment.
- **Primary job:** upload one clear photo, understand what is visible, and leave with a morning and night routine.
- **Vernacular to borrow from:** dermatoscope rings, skin-layer cross-sections, lab slides, pH and ingredient labels, progress over weeks — not "growth", "funnels", or enterprise SaaS metrics.

The product deals with personal, slightly vulnerable data. The interface should feel like a calm examination room, not a beauty ad and not a hospital portal.

---

## 2. Pass 1 — initial design plan

### Color (tokens to add to Tailwind config)

| Token | Hex | Role |
| --- | --- | --- |
| `ink` | `#17201E` | Text and structural lines; a deep green-black, not tinted `#0B0B0B` |
| `chalk` | `#F4F7F5` | Page ground; cool examination-room off-white, not warm cream `#F4F1EA` |
| `sage` | `#B8C9C0` | Quiet panels, dividers, disabled states |
| `skin` | `#E7BFA6` | Only around image framing and human-reference elements |
| `iodine` | `#6B4E8C` | The single accent: active state, primary action, the analysis ring |
| `clarify` | `#B4472F` | Reserved strictly for "needs attention" states, never decoration |

Do not use terracotta `#D97757`, acid green, vermilion-on-black, or a saturated healthcare blue. Those are tells, not choices.

### Type

- **Display:** `Newsreader` (variable serif, optical sizing on). Used for the hero statement, analysis headlines, and large result values. Set with tight leading (~1.05) and normal sentence case.
- **Text / UI:** `Public Sans`. Used for body, controls, labels, and tables. Distinct from Newsreader but not a neutral default like Inter or Roboto.
- **Scale:** 1.25 modular scale — `0.8 / 1 / 1.25 / 1.563 / 1.953 / 2.441 / 3.052rem`.
- **Measure:** body copy max ~62 characters. Serif paragraphs get slightly more line-height than sans.
- **Forbidden habits:** accenting one word in a headline, ALL-CAPS eyebrow labels, middle-dot meta strings, `WORD — fragment` labels, monospace data labels, and a `→` appended to every link.

### Layout

Left-aligned, asymmetric, and content-first. A narrow vertical navigation rail holds wayfinding; the main canvas holds one focal artifact at a time. No identical card grids.

Upload / landing shell:

```text
┌──────┬────────────────────────────────────────────┐
│ rail │  Newsreader hero, left aligned             │
│      │  "See what your skin is showing."          │
│ nav  │                                            │
│      │  ┌──────────────────────────────────────┐  │
│      │  │  ◯  dermoscope drop zone             │  │
│      │  │     Upload a clear photo             │  │
│      │  └──────────────────────────────────────┘  │
│      │  JPG, PNG or WEBP · under 10 MB            │
└──────┴────────────────────────────────────────────┘
```

Analysis result shell — the ring is the one memorable element:

```text
┌──────┬──────────────────────────┬──────────────────┐
│ rail │   ◎ photo in iodine ring │  Findings list   │
│      │   concentric guides      │  plain language  │
│ nav  │   one crosshair          │  confidence as   │
│      │                          │  text + bar      │
│      │   Skin type: ...         │  Morning / Night │
└──────┴──────────────────────────┴──────────────────┘
```

History shell — a timeline only because history genuinely is a sequence:

```text
┌──────┬────────────────────────────────────────────┐
│ rail │  Mar 12  ──●──  Jun 04  ──●──  Sep 18       │
│      │    spots       texture      overall         │
│ nav  │  each point opens its own result            │
└──────┴────────────────────────────────────────────┘
```

Alignment: left. Center only the drop-zone prompt inside its frame. Justify nothing.

### Principles

1. **One bold artifact, quiet everything else.** The iodine dermoscope ring gets the risk; navigation, cards, and labels stay disciplined.
2. **Evidence over hype.** Show confidence and dates honestly. Never imply a medical diagnosis.
3. **Privacy is visible.** Mention that images stay private near the upload control, not buried in a footer.
4. **Structure means something.** Use rings, dividers, and numbered markers only when there is a real sequence (the routine steps and the history timeline).
5. **Motion answers a question.** The only unprompted motion is the ring drawing once when a first result appears. Everything else animates because the user opened, expanded, or confirmed something.

---

## 3. Pass 2 — critique against the brief and revisions

I tested the plan against a generic "AI health dashboard" prompt and found where it drifted, then revised:

| Drift found | Revision and reason |
| --- | --- |
| Warm cream + high-contrast serif + terracotta accent is the most common generated look and would clash with a clinical subject. | Switched the ground to cool `chalk` and the accent to `iodine`. The serif stays, but it works against a different palette and is never used as a one-word headline trick. |
| A grid of identical rounded result cards is the SaaS-card kit. | Replaced with an asymmetric two-column result view: one large framed image artifact plus a plain findings list. Hierarchy now comes from scale and position, not repeated cards. |
| "01 / 02 / 03" markers everywhere would falsely imply a sequence. | Reserved numbering for the actual morning/night routine steps and the history timeline; findings are a list, not a process. |
| ALL-CAPS eyebrows and middle-dot meta strings appeared in the first wireframe draft. | Removed. Section names are sentence case and stand alone. |
| Gradient washes and per-card fade-in on scroll read as templated. | Cut. Background is flat `chalk`; the only motion is the single ring reveal, with `prefers-reduced-motion` respected. |
| "AI-powered insights" style copy sells rather than explains. | Copy now states what happens: "Upload a clear photo", "See your analysis", "Save routine". |

After this review the plan is specific enough to build from. If a future screen cannot explain why its palette, type, or structure differs from another skin-health app, revise it before writing code.

---

## 4. Build rules for `frontend/src`

- Add the tokens above to `frontend/tailwind.config.js` under `theme.extend.colors` and `theme.extend.fontFamily`. Keep `src/styles/index.css` as the Tailwind entry point; put component-specific rules in `src/styles/` only when Tailwind utilities are the wrong tool.
- Watch CSS specificity: a `.section` selector and an element selector like `.cta` can cancel padding/margin. Prefer one naming system per component and verify rendered spacing.
- Keep body line length under 80 characters. Use `1.25` scale values, not arbitrary pixel sizes.
- Motion: one orchestrated reveal on first result. Use `motion-reduce:` utilities or a media query so reduced-motion users see the final state immediately.
- Accessibility floor: visible keyboard focus in `iodine`, 4.5:1 text contrast, labelled image upload, alt text for any user image, and responsive layout down to mobile. Do not announce these qualities in the UI.
- Critique each screen after building: remove one accessory if it does not serve the brief. Take a screenshot when the environment allows it.

## 5. Writing rules

- Write from the user's point of view, in plain sentence case.
- Buttons say exactly what happens: `Upload photo`, `See analysis`, `Save routine`, `Try another photo`. A saved routine produces a `Routine saved` confirmation — same words.
- Errors state what happened and the fix: `We couldn't read that file. Use a JPG, PNG, or WEBP under 10 MB.` No apologies, no vague "something went wrong".
- Empty states invite action: `No analyses yet. Add your first photo to see what's visible.`
- Never claim diagnosis, treatment, or certainty. Use "visible concerns" and "may indicate" language where appropriate.
- Each element does one job. Cut filler words and marketing adjectives.

## 6. Scope note

This document is design guidance only. It does not add model predictions, datasets, or application features. Implementation remains staged in `frontend/src/components/`, `pages/`, `layouts/`, `services/`, `hooks/`, `context/`, and `styles/`.

Source skill: `anthropics/skills` → `frontend-design`, Apache-2.0. Full license terms were read from the skill's supporting `LICENSE.txt` during generation.
