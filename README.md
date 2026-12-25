# A Good World Model Does Not Paint Prettier Video — It Predicts What Happens When You Push Something

An accessible, first-principles study of **UPenn CIS 6280: World Models** ([course page](https://www.cis.upenn.edu/~cis6280/) / [course mirror](https://jiataogu.me/cis6280-world-models/)). A physical world model tracks hidden state from noisy sensors and predicts how actions change a scene before a machine moves. Primary course materials are pinned with SHA-256 hashes and paired with reproducible, zero-GPU Python verification scripts.

## A Machine Cannot Control the Physical World Without Simulating Cause and Effect First

Acting on a single camera frame fails because photographs hide velocity, friction, and objects behind other objects. Every working physical controller in this course links the same repeating loop:

1. **Sense the scene:** Cameras, joint encoders, and range finders deliver partial, noisy measurements.
2. **Infer hidden state:** The estimator blends fresh readings with prior motion to track speed, direction, and friction.
3. **Predict the effect of an action:** Given a proposed motor command, the dynamics model forecasts physical change.
4. **Compare candidate plans:** Before moving hardware, the controller tests candidate action sequences to avoid collisions and dead ends.
5. **Act and correct:** The robot executes the immediate move, reads fresh sensors, and cancels prediction drift.

![Closed physical loop from camera sensors through compact state estimation and persistent three-dimensional geometry to robotic action.](whitepaper/assets/world_models_overview_25d.jpg)

*A wall camera feeds a state-estimator unit tracking hidden physical variables, sending checked commands to the arm and correcting on every new reading.*

## A Model That Predicts Flat Pixels Forgets What Was Behind the Camera When It Turns Around

Flat pixel-by-pixel video predictors have no shared map of three-dimensional space. Small frame-by-frame errors compound until walls shift, doorways move, or objects vanish after a full camera orbit. Anchoring every view to shared three-dimensional point coordinates keeps room geometry aligned when the camera returns to where it started.

![Comparison showing drift from two-dimensional frame rollouts versus tight alignment from persistent three-dimensional point anchors on a full camera orbit.](whitepaper/assets/world_models_self_forcing_3d_25d.jpg)

*Left: flat frame-by-frame prediction lets small errors compound. Right: persistent three-dimensional anchors keep room geometry aligned across a full turn.*

## Waiting for a Full Video Frame to Render Makes a Robot Slip Before It Can React

Co-training future video prediction with robot actions transfers physical dynamics from abundant video into scarce robot policies. Pausing a physical robot to render full video frames before choosing the next motor command injects fatal dead time into the control loop, especially when surface friction shifts mid-motion. Learning physics from video offline while decoding motor actions directly at runtime keeps hardware responsive.

![Robotic arm tracking a sliding object under a sudden surface friction drop using fast direct action decoding.](whitepaper/assets/world_models_wam_sim2real_25d.jpg)

*A control workstation sends planned trajectories to a physical arm, where live sensor feedback and direct action decoding recover from sudden surface slip without waiting on slow video rendering.*

## What Separates a Lab Demo From a System Safe Enough to Run on Real Hardware

Every mechanism studied in this repository is backed by a deterministic zero-GPU verification script recorded in `data/exports/lab-verification-results.json` and inspectable in [site/labs.html](site/labs.html). Each script isolates one physical limit and states the exact condition that would disprove the fix:

| Mechanism Tested | Physical Limit | Why the Baseline Fails | What the Fix Changes |
|---|---|---|---|
| **Action-predictive compact states** (`lab01_latent_jepa`) | Rewarding looks over control | Pixel reconstruction spends capacity on uncontrollable background motion. | Drops pixel decoding during state learning so capacity tracks only controllable dynamics. |
| **Self-fed rollouts and curved flow jumps** (`lab02_video_self_forcing`) | Compounding errors and slow sampling | Clean-history training unravels on self-generated frames; straight stepping crawls. | Trains on self-generated rollouts and learns direct curved flow shortcuts. |
| **Persistent 3D point anchors** (`lab03_spatial_3d_loop_closure`) | Flat-frame spatial amnesia | Unanchored flat rollouts lose room alignment after a full camera turn. | Projects every view from shared three-dimensional point coordinates. |
| **Offline video training with direct action decoding** (`lab04_wam_latency_sim2real`) | Control-loop waiting under friction shift | Rendering full video delays motor response while objects slide away. | Keeps video learning offline and decodes motor actions directly inside the live loop. |
| **Closed-loop Kalman belief filtering** (`lab05_kalman_belief_filter`) | Hidden physical state | Raw sensors inject jitter; blind memory rollouts drift without bound. | Blends dynamics forecasts with live sensor readings at every tick. |
| **Terminal value foresight and compiled policies** (`lab06_horizon_myopia_dreamer`) | Short horizons and live search lag | Short cutoffs walk into dead ends; live trajectory search stalls control. | Attaches a terminal value estimate and compiles repeated search into fast policy weights. |
| **Exact-likelihood normalizing flows** (`lab07_normalizing_flow_ood_likelihood`) | Split futures and impossible shortcuts | Squared-error loss blurs valid left and right paths into an impossible wall crossing. | Scores exact probability density to keep valid branches and reject impossible jumps. |
| **Closed-loop physical evaluation** (`lab08_visual_proxy_vs_physics_eval`) | Visual beauty proxy trap | Sharpness leaderboards select glossy video models that fail physical contact tasks. | Ranks candidate world models by closed-loop physical task completion. |

## How Primary Sources, Study Briefs, Surveys, and Verification Scripts Fit Together

Separating raw evidence from synthesis keeps every claim inspectable back to its source:

- **Primary sources (`raw-material/`):** Course lecture PDFs and extracted text live under `raw-material/lectures/manifest.json` and `raw-material/extracted/`, alongside fetched syllabus readings in `raw-material/resources/manifest.json` (with gated or video-only links marked `metadata_only`).
- **Concept briefs and deep surveys:** Plain-language synthesis briefs live in `mml/`, lecture-level Why-Ladder packets in `analysis/why-ladder/`, and topic deep dives in `research/deep-surveys/`.
- **Syllabus and frontier surveys (`analysis/survey/`):** [syllabus-and-resources-survey.md](analysis/survey/syllabus-and-resources-survey.md), [world-models-trends-and-subtrends-atlas.md](analysis/survey/world-models-trends-and-subtrends-atlas.md), and `taxonomy.json`.
- **Whitepaper, keynote deck, and offline reader:** [whitepaper/world-models-big-picture-whitepaper.md](whitepaper/world-models-big-picture-whitepaper.md), [slides/conference-keynote-deck.md](slides/conference-keynote-deck.md), [site/index.html](site/index.html), [site/whitepaper.html](site/whitepaper.html), [site/deck.html](site/deck.html), [site/themes.html](site/themes.html), [site/lectures.html](site/lectures.html), [site/survey.html](site/survey.html), [site/labs.html](site/labs.html), and [site/learn.html](site/learn.html).

## Running Offline Verification and Meaning Review

All validation checks and local reader assets run offline without network calls:

```bash
python3 scripts/validate_all.py
```

Draft packets carry `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until human Meaning Review completes:

```bash
python3 scripts/why_ladder.py review analysis/why-ladder/<slug>.json --decision accept --note "Verified"
```

The landing page in `site/index.html` uses local assets in `site/` and makes zero external network requests. To rebuild the kit bundle from a sibling checkout:

```bash
scripts/build_site_from_kit.sh ../signal-desk-ui
```
