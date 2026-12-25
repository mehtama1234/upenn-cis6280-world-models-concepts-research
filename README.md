# UPenn CIS 6280: World Models (Fall 2026, Jiatao Gu)

This source-pinned repository studies **UPenn CIS 6280: World Models** ([course page](https://www.cis.upenn.edu/~cis6280/) / [course mirror](https://jiataogu.me/cis6280-world-models/)). A world model tracks hidden physical state from noisy sensors and predicts how actions change that state. Every brief, survey, and lab pins primary sources with SHA-256 hashes and deterministic Python checks.

## Why does a closed-loop world model require five distinct steps?

Acting on one camera frame fails because sensors hide velocity, friction, and occluded objects. A working closed-loop system links five steps:

1. **Read noisy sensors:** Cameras, joint encoders, and range finders deliver partial, noisy measurements.
2. **Estimate hidden state:** The estimator blends fresh readings with prior estimates to track velocity and friction.
3. **Predict next state:** Given a candidate motor command, the dynamics model forecasts physical change.
4. **Compare candidate plans:** Before moving hardware, the controller evaluates candidate sequences to avoid collisions.
5. **Execute and correct:** The robot runs the immediate move, reads fresh sensors, and updates its estimate.

![2.5D architectural plate showing a wall-mounted camera wired to a state-estimator unit driving a robot arm inside a gridded 3D workspace](whitepaper/assets/world_models_overview_25d.jpg)

*A wall camera feeds a state-estimator unit tracking hidden variables. It sends checked commands to the arm and updates on every reading.*

## Why do 2D video rollouts drift while persistent 3D geometry holds?

Flat 2D frame predictors accumulate tiny pixel slips step by step until long rollouts fracture. Anchoring viewpoints to persistent 3D coordinates keeps room geometry aligned across a full 360-degree turn.

![2.5D architectural plate comparing compounding 2D frame drift on the left against a 360-degree camera ring anchored inside a persistent 3D room box on the right](whitepaper/assets/world_models_self_forcing_3d_25d.jpg)

*Left: flat 2D frame prediction lets small errors compound. Right: persistent 3D anchors keep geometry aligned across a 360-degree turn.*

## Why must World-Action Models decouple slow rollouts from live control?

Co-training future video prediction with actions transfers physical dynamics from video into scarce robot policies. Yet pausing a robot for `810 ms` to render video ruins tracking under friction shifts. Direct test-time decoding (`190 ms`) preserves physical dynamics at real-time speed.

![2.5D architectural plate showing a simulation workstation sending action plans to a physical robot arm on a test rail with a closed-loop sensor feedback line](whitepaper/assets/world_models_wam_sim2real_25d.jpg)

*A workstation sends planned trajectories to a physical arm. Live sensor feedback lets direct decoding correct friction shifts without waiting on slow video rollouts.*

## Why do eight zero-GPU labs verify every core mechanism in this repository?

Claims without reproducible tests hide failure modes. Pure-Python labs in `data/exports/lab-verification-results.json` verify each core mechanism deterministically without GPUs:

| # | Mechanism Tested | Fundamental Limit | Verified Result (`data/exports/lab-verification-results.json`) |
|---|---|---|---|
| 1 | Action-predictive latent features vs. pixel reconstruction under `18.61x` clutter | `incentive_or_proxy_gap` | Pixel reconstruction captures `0/2` controllable dims (MSE `1.0`); latent JEPA captures `2/2` (MSE `0.0001`). |
| 2 | Self Forcing rollout training and 2-step Flow Maps | `feedback_or_delay` | Self Forcing cuts 50-step drift from `4.2374` to `0.3806`; 2-step Flow Map hits `0.0064` vs. `0.5183` (2-step Euler) and `0.02` (50-step Euler). |
| 3 | Persistent 3D point anchors vs. unanchored 2D rollout on a 360-degree turn | `boundary_constraint` | Persistent 3D anchors cut loop-closure error from `11.21` px to `1.02` px (`10.96x` reduction). |
| 4 | Direct `190 ms` action decoding vs. slow `810 ms` rollout-then-act under `0.45x` friction | `waiting_or_movement` | Slow `810 ms` WAM degrades cost to `2.062` (worse than nominal `0.1452`); fast `190 ms` decoding cuts cost to `0.0162`. |
| 5 | Closed-loop Kalman belief filtering vs. raw sensing and blind open-loop rollout | `information` | Kalman filtering cuts position RMSE to `0.2208` vs. `0.4507` raw sensing and `3.3985` open-loop rollout. |
| 6 | Short-horizon planning with terminal value bootstrapping and Dreamer amortization | `boundary_constraint` | Terminal value `V_psi(x_H)` flips Plan B (`8.1`) over myopic Plan A (`5.0`); Dreamer cuts search from `45,000` steps/tick to `1`. |
| 7 | Exact log-likelihood scoring via Normalizing Flows | `information` | Exact density separates valid branches (`-0.562`) from blurred averages (`-16.196`, margin `15.633`) and teleports (`-65.868`). |
| 8 | Visual aesthetics proxy vs. closed-loop physical control evaluation | `incentive_or_proxy_gap` | Ranking by visual polish selects a 2D renderer (`31.0%` success) over a 3D action model (`92.0%`), losing `61.0` points. |

## Why are primary sources, briefs, surveys, and web pages separated into distinct layers?

Separating raw evidence from synthesis keeps every claim auditable:

- **Primary sources (`raw-material/`):** All 21 lecture PDFs (`1,342` slides) live in `raw-material/lectures/manifest.json` and `raw-material/extracted/*.txt`. Another 35 readings live in `raw-material/resources/manifest.json` (29 fetched; 6 video/gated items marked `metadata_only`).
- **Concept briefs:** Eight handcrafted synthesis briefs live in `mml/*.md`. Twenty validated lecture packets live in `analysis/why-ladder/`.
- **Surveys (`analysis/survey/`):** [syllabus-and-resources-survey.md](analysis/survey/syllabus-and-resources-survey.md), [world-models-trends-and-subtrends-atlas.md](analysis/survey/world-models-trends-and-subtrends-atlas.md), and `taxonomy.json` map 5 themes and 18 subthemes.
- **Whitepaper, deck, and reader:** [whitepaper/world-models-big-picture-whitepaper.md](whitepaper/world-models-big-picture-whitepaper.md), [slides/conference-keynote-deck.md](slides/conference-keynote-deck.md), [site/whitepaper.html](site/whitepaper.html), [site/deck.html](site/deck.html), and [site/index.html](site/index.html). The reader links [themes](site/themes.html), [lectures](site/lectures.html), [survey](site/survey.html), [labs](site/labs.html), and [workbench](site/learn.html).

## Why do validation, review gates, and the local site build run offline?

Offline checks ensure reproducibility without network calls. Run the full repository gate with:

```bash
python3 scripts/validate_all.py
```

Every draft packet keeps `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until human Meaning Review completes:

```bash
python3 scripts/why_ladder.py review analysis/why-ladder/<slug>.json --decision accept --note "Verified"
```

`site/index.html` uses the `signal-desk-ui` kit with local assets in `site/sd-kit/` and makes zero network requests. `site/site.json` records the kit commit and export date, while older pages remain under `earlier-index.html`. Rebuild it with a sibling checkout:

```bash
scripts/build_site_from_kit.sh ../signal-desk-ui
```
