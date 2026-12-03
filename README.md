# UPenn CIS 6280 · World Models (Fall 2026, Jiatao Gu) — First-Principles Research Desk

Source-pinned, plain-language-first research repository covering **UPenn CIS 6280: World Models** ([course page](https://www.cis.upenn.edu/~cis6280/) / [mirror](https://jiataogu.me/cis6280-world-models/)), built on the **Research-Signals Provenance + 5-Rung Why-Ladder + Mental-Model-Lab (MML) 3-Layer Standard**.

## What Is Inside

- **Primary Sources (`raw-material/`):**
  - All **21 lecture PDFs** (Lectures 01–19 + Handwritten LGSSM Notes + Special Topic: Normalizing Flows for World Models; **1,342 slides** total) SHA-256 hashed in `raw-material/lectures/manifest.json` and extracted to `raw-material/extracted/*.txt` with per-page markers and `raw-material/extracted/index.json`.
  - All **35 external syllabus readings & resources** cataloged in `raw-material/resources/manifest.json` (29 public web/PDF essays, tutorials, workshops, surveys, and landmark system pages fetched and SHA-256 pinned in `raw-material/resources/fetched/`; 6 video/gated items honestly marked `metadata_only`).
- **20 Source-Pinned 5-Rung Why-Ladder + MML Concept Briefs (`analysis/why-ladder/`):**
  - One validated JSON packet + rendered Markdown brief per lecture (L01–L19 + Special Topic: Normalizing Flows), passing `scripts/why_ladder.py validate-all` with zero Layer-1 jargon, zero circular result-words, and explicit `disproof_test` + unfamiliar transfer rubrics.
- **Themes, Subthemes & 35-Resource Survey (`analysis/survey/`):**
  - `analysis/survey/taxonomy.json` and `analysis/survey/syllabus-and-resources-survey.md`: **5 Themes × 18 Subthemes** triangulated across **Academia**, **Industrial Research Labs**, and **Industry Practice**, mapped to the **6 fundamental limits** and cross-linked to sibling first-principles course repos.
- **5 Zero-GPU Deterministic Verification Labs (`experiments/run_all.py`):**
  - Pure-Python, zero-dependency experiments verifying each theme's core causal claim:
    1. Kalman belief-state filtering vs. open-loop rollout under partial observability (`information`)
    2. JEPA action-predictive latent vs. pixel-reconstruction bottleneck under background distractors (`information`)
    3. Teacher Forcing vs. Self Forcing 50-step rollout drift & 2-step Flow-Map distillation (`feedback_or_delay` / `waiting_or_movement`)
    4. 360° camera loop-closure consistency: persistent 3D points vs. 2D frame rollout (`boundary_constraint`)
    5. Sim-to-real friction shift: nominal policy vs. domain randomization vs. online-adapted World-Action Model (`sample_support`)
- **Signal Desk Editorial Reader (`site/`):**
  - Local-only static HTML reader (`index.html`, `themes.html`, `lectures.html`, `lectures/*.html`, `survey.html`, `labs.html`) built with vendored `site/kit/` assets and SHA-256 `site/manifest.json`.

## Validation & Build Commands

```bash
python3 scripts/validate_all.py
```

## Review Gate

All draft packets carry `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until a human completes Meaning Review (`Accept / Revise / Reject`) via:

```bash
python3 scripts/why_ladder.py review analysis/why-ladder/<slug>.json --decision accept --note "Verified"
```

## Website

`site/index.html` is the course's start page, built from the signal-desk-ui kit: one page for each unit, a sources page
with every number, its source and where in it, and the kit's own CSS, one script and fonts in `site/sd-kit/`. It makes
no network request. The older pages stay in `site/`; the start page lists `earlier-index.html` and the pages its menu links to under "Earlier notes".

To rebuild it, with a signal-desk-ui checkout beside this one (run `npm ci` there once):

```bash
scripts/build_site_from_kit.sh ../signal-desk-ui
```

Open `site/index.html` in a browser; the folder also works from any static host. `site/site.json` records the kit
commit and the export date.

The older page builders in `scripts/` were left as they are; if one of them writes `site/index.html` again, run
`scripts/build_site_from_kit.sh` after it to put the kit start page back.
