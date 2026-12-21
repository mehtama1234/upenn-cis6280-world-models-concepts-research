# UPenn CIS 6280: World Models (Fall 2026, Jiatao Gu)

A source-pinned, plain-language study repository for **UPenn CIS 6280: World Models** ([course page](https://www.cis.upenn.edu/~cis6280/) / [course mirror](https://jiataogu.me/cis6280-world-models/)). A world model is a computer program that estimates the hidden physical state of an environment from noisy sensors and predicts how that environment will change when a person or robot takes an action.

---

## Start Here: How a World Model Works (In 5 Plain Steps)

1. **Read noisy sensors** — Cameras, joint sensors, and distance meters capture partial, blurred, or blocked measurements rather than the complete physical scene.
2. **Estimate hidden physical state** — The model combines new sensor readings with its previous state estimate to track quantities a single camera frame cannot show, including velocity, blocked objects, and surface friction.
3. **Predict next state given an action** — Given a candidate motor command or steering input, the model forecasts how the physical state will change one or more steps into the future.
4. **Check candidate action plans** — Before moving physical hardware, the controller compares multiple candidate action sequences using those predicted outcomes to avoid collisions and reach a target.
5. **Execute and correct with live measurements** — The system runs only the immediate action, reads fresh sensor data, and corrects its state estimate before choosing the next step.

---

## Featured Deliverables

- **Big-Picture Whitepaper (Markdown):** [whitepaper/world-models-big-picture-whitepaper.md](whitepaper/world-models-big-picture-whitepaper.md)
- **Big-Picture Whitepaper (Web Edition):** [site/whitepaper.html](site/whitepaper.html)
- **16-Slide Keynote Deck (Markdown):** [slides/conference-keynote-deck.md](slides/conference-keynote-deck.md)
- **16-Slide Keynote Deck (Web Edition):** [site/deck.html](site/deck.html)
- **Editorial Reader Home:** [site/index.html](site/index.html) (links to [themes](site/themes.html), [20 lecture briefs](site/lectures.html), [35-resource survey](site/survey.html), [zero-GPU labs](site/labs.html), and [active learning workbench](site/learn.html))

## Visual Architecture Plates

### 1. Closed-Loop World Model Pipeline
![2.5D architectural plate showing a wall-mounted camera wired to a state-estimator unit driving a robot arm inside a gridded 3D workspace](whitepaper/assets/world_models_overview_25d.jpg)

*Plain-English reading: A camera observes the workspace and feeds measurements into a state-estimator cube. The estimator tracks hidden physical variables and sends checked action commands to the robot arm inside the gridded 3D room, then updates its state on every new reading.*

### 2. Why 2D Video Rollouts Drift vs. Persistent 3D Geometry
![2.5D architectural plate comparing compounding 2D frame drift on the left against a 360-degree camera ring anchored inside a persistent 3D room box on the right](whitepaper/assets/world_models_self_forcing_3d_25d.jpg)

*Plain-English reading: On the left, predicting flat 2D video frames one after another lets small prediction errors compound until later frames fracture and drift away from physical reality. On the right, anchoring every camera viewpoint to a persistent 3D spatial map keeps geometry aligned when the camera completes a full 360-degree turn.*

### 3. Fast Direct Action Decoding and Real-World Friction Correction
![2.5D architectural plate showing a simulation workstation sending action plans to a physical robot arm on a test rail with a closed-loop sensor feedback line](whitepaper/assets/world_models_wam_sim2real_25d.jpg)

*Plain-English reading: On the left, a workstation simulates arm motion and sends planned trajectories along the rail to a physical robot gripping a block. The green return path carries live sensor measurements back to the controller so fast direct action decoding corrects for real-world surface friction shifts without waiting on slow multi-step video rollouts.*

---

## What Is Inside

- **Primary Sources (`raw-material/`):**
  - All **21 lecture PDFs** (Lectures 01–19, Handwritten Linear-Gaussian State-Space Notes, and Special Topic: Normalizing Flows for World Models; **1,342 slides** total) SHA-256 hashed in `raw-material/lectures/manifest.json` and extracted to `raw-material/extracted/*.txt` with per-page markers and `raw-material/extracted/index.json`.
  - All **35 external syllabus readings and resources** cataloged in `raw-material/resources/manifest.json` (29 public web and PDF sources fetched and SHA-256 pinned in `raw-material/resources/fetched/`; 6 video or gated items marked `metadata_only`).
- **20 Source-Pinned Concept Briefs (`analysis/why-ladder/`):**
  - One validated JSON packet and rendered Markdown brief per lecture (Lectures 01–19 plus Normalizing Flows), built with the 5-Rung Why-Ladder and Mental-Model-Lab 3-Layer plain-language standard, passing `scripts/why_ladder.py validate-all`.
- **Themes, Subthemes, and 35-Resource Survey (`analysis/survey/`):**
  - `analysis/survey/taxonomy.json` and `analysis/survey/syllabus-and-resources-survey.md`: **5 Themes × 18 Subthemes** triangulated across **Academia**, **Industrial Research Labs**, and **Industry Practice**, mapped to the **6 fundamental limits** (`information`, `waiting_or_movement`, `feedback_or_delay`, `sample_support`, `boundary_constraint`, `incentive_or_proxy_gap`).
- **8 Zero-GPU Deterministic Verification Labs (`data/exports/lab-verification-results.json`):**
  - Pure-Python, reproducible experiments testing each core mechanism without graphics hardware:

| # | Mechanism Tested | Fundamental Limit | Verified Result (`data/exports/lab-verification-results.json`) |
|---|---|---|---|
| 1 | Action-predictive hidden features vs. pixel reconstruction under 18.61× background clutter | `incentive_or_proxy_gap` | Pixel reconstruction captures `0/2` controllable variables (planning squared error `1.0`); action-conditioned hidden-feature prediction captures `2/2` (squared error `0.0001`). |
| 2 | Training on generated past frames (Self Forcing) and 2-step Flow Maps | `feedback_or_delay` | Self Forcing cuts 50-step rollout error from `4.2374` to `0.3806`; a 2-step Flow Map reaches `0.0064` error vs. `0.5183` for 2-step Euler and `0.02` for 50-step Euler (25× fewer steps). |
| 3 | Persistent 3D point anchors vs. unanchored 2D frame rollout on a 360-degree turn | `boundary_constraint` | Persistent 3D anchors cut loop-closure reprojection error from `11.21` pixels to `1.02` pixels (`10.96×` reduction). |
| 4 | Direct fast action decoding vs. slow rollout-before-acting under `0.45×` friction shift | `waiting_or_movement` | A slow `810 ms` rollout-before-acting controller degrades tracking cost to `2.062` (worse than nominal `0.1452`); fast `190 ms` direct decoding cuts cost to `0.0162`. |
| 5 | Closed-loop Kalman state filtering vs. raw sensing and blind open-loop rollout | `information` | Closed-loop state filtering cuts position error to `0.2208` vs. `0.4507` for raw noisy sensors and `3.3985` for blind open-loop rollout. |
| 6 | Short-horizon planning with terminal value estimation and pre-trained policy reuse | `boundary_constraint` | Without future value estimation, a 2-step planner picks short-sighted Plan A (`5.0` vs. `0.0`); adding future value flips the choice to Plan B (`8.1` vs. `5.0`) and pre-trained policy reuse cuts test-time search from `45,000` rollout steps per tick to `1`. |
| 7 | Exact probability density scoring via Normalizing Flows | `information` | Exact log-likelihood separates valid branching futures (`-0.562`) from blurred invalid averages (`-16.196`, margin `15.633`) and impossible teleport jumps (`-65.868`). |
| 8 | Visual polish benchmarks vs. closed-loop physical control evaluation | `incentive_or_proxy_gap` | Selecting by visual polish picks a 2D renderer with `31.0%` closed-loop success instead of a physically grounded 3D action model with `92.0%` success (`61.0` percentage-point loss). |

- **Editorial Reader (`site/`):**
  - Local static HTML reader (`index.html`, `whitepaper.html`, `deck.html`, `themes.html`, `lectures.html`, `lectures/*.html`, `survey.html`, `labs.html`, `learn.html`) built with vendored `site/kit/` assets and SHA-256 `site/manifest.json`.

---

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
