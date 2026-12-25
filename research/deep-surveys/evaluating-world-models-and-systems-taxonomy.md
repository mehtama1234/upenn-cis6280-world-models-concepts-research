---
title: "A Model Can Generate Cinema-Quality Video and Still Fail to Pick Up a Mug"
slug: "evaluating-world-models-and-systems-taxonomy"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Model Can Generate Cinema-Quality Video and Still Fail to Pick Up a Mug

A world model can produce glossy video while breaking basic physics and misguiding every robot decision. Picking the right model requires separating visual appeal from physical accuracy and closed-loop control utility. This survey synthesizes the CIS 6280 syllabus readings, the World Labs taxonomy, and modern world-model benchmarks.

Verified local sources:
- `analysis/survey/syllabus-and-resources-survey.md`
- `analysis/survey/taxonomy.json`
- `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
- `raw-material/resources/fetched/from-words-to-worlds-fei-fei-li.txt`
- `raw-material/resources/fetched/genie-google-deepmind.txt`
- `raw-material/resources/fetched/marble-world-labs.txt`
- `raw-material/resources/fetched/gaia-4-wayve.txt`
- `raw-material/resources/fetched/aido-cell-simulator-genbio-ai.txt`
- `raw-material/resources/fetched/daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`
- `papers/CATALOG.md`
- `data/exports/lab-verification-results.json` (`lab08_visual_proxy_vs_physics_eval`)

## Renderers Paint Pixels, Simulators Hold Geometry, and Planners Choose Actions

Reviewing all `35` syllabus resources reveals one clear split from World Labs' *A Functional Taxonomy of World Models*. First, Renderers such as Genie train on abundant 2D internet video to synthesize interactive visual rollouts.

However, Renderers lack persistent 3D state and physical conservation rules. Second, Persistent 3D and Multi-Scale Simulators include Marble, GAIA-4, and the AIDO Cell Simulator.

They preserve spatial geometry, reactive driving counterfactuals, or cellular perturbation dynamics. Yet they face severe scarcity of 3D and scientific training data.

Third, Planners and latent control models include DreamerV3, DayDreamer, joint-embedding video predictors, and DINO-WM. They predict compact task-relevant states for fast hardware control.

Planners give up photorealistic video output and risk simulator exploits during optimization. No single class wins every task because each handles a different data or physical constraint.

## Grading a World Model by Visual Sharpness Selects Systems That Fail Real Control

CIS 6280 reserves its capstone session for evaluating world-model utility, reliability, and open problems. Standard video metrics such as `FID` and aesthetic preference check whether frames look sharp and smooth.

They do not check whether objects conserve mass, persist behind occluders, or obey steering commands. This creates a sharp incentive and proxy gap.

A model can win top visual scores while shrinking moving objects or ignoring action switches. It can even invent new doors after a camera turns around. Selecting by visual score therefore picks the wrong system for physical control.

Lab 08 (`lab08_visual_proxy_vs_physics_eval`) measures this exact selection loss. Picking the top model by visual aesthetics chooses a glossy 2D renderer. That renderer hits only `31.0%` closed-loop task success.

Picking by physical utility selects a grounded 3D World-Action Model at `92.0%` closed-loop success. That exposes a `61.0` percentage-point loss caused by the visual-proxy gap.

A direct disproof test ranks candidate world models by aesthetic score and by closed-loop task success on the same benchmark. If visual rank tracked control rank reliably, that `61.0`-point gap would vanish.

## Passive Video Replay Never Tests What Happens When an Agent Changes Course

Testing a world model on recorded open-loop videos only checks whether it repeats past footage. As GAIA-4 notes in autonomous driving, a passive *world-on-rails* replay never shows how other drivers react when the ego car swerves.

True utility requires counterfactual testing. Counterfactual testing checks what happens when the agent deliberately departs from recorded logs.

WorldModelBench (NeurIPS 2025) evaluates `14` models with `67K` human labels to catch physical failures such as mass-conservation breaches. Its automated judger beats GPT-4o by `+8.6%`.

WorldScore (ICCV 2025) compares `19` 3D, 4D, and video models across `3,000` scenes. It scores controllability, visual quality, and dynamics together.

## Flawed Benchmark Protocols Scramble Model Rankings Even Before Physics Changes

Even a physics benchmark can mislead engineers when its prompts or clips hold hidden confounders. Physics-IQ Verified (2026) audited an existing filmed physics suite.

The authors refined `57.6%` of its samples and `34.8%` of its prompts using balanced sample-level scoring. Removing those confounding flaws caused a Kendall's $\tau = 0.46$ ranking shift across `6` image-to-video models.

That large rank reversal proves that benchmark hygiene is mandatory. When prompts leak answers or score unevenly, leaderboard gains measure prompt quirks rather than real physics.

## Useful Evaluation Separates Action Fidelity, Control Speed, and Spatial Memory

Collapsing an interactive world model into one summary number hides why a system fails. WorldMark (2026) tests `10` different world models across `500` standardized cases.

It uses per-model adapters to translate one shared WASD-style action vocabulary across all models. Instead of one visual grade, WorldMark reports five separate control-systems scores.

Those scores are direction accuracy, direction purity, response latency, motion stability, and world memory. Splitting those axes reveals concrete engineering failures.

It shows whether a model ignores left turns, reacts two seconds late, or forgets a hallway after turning around. Engineers can then fix the exact failing part instead of guessing from one blurred average.

## No Single World Model Delivers Visual Detail, Persistent Geometry, and Real-Time Control Together

The CIS 6280 syllabus highlights `8` landmark systems: DreamerV3, joint-embedding video predictors, Genie, Marble, GAIA-4, AIDO Cell Simulator, DayDreamer, and DINO-WM. None of them achieves visual realism, 3D physical persistence, and millisecond closed-loop control at the same time.

Video models hold broad visual knowledge but drift in 3D space. Persistent 3D simulators hold spatial memory but lack abundant dynamic interaction data.

Latent planners run fast on real robots but omit human-auditable pixels. That three-way tension explains why frontier work converges toward hybrid 3D, latent, and action-conditioned designs.

## Existing Benchmarks Still Leave Real Contact and Closed-Loop Gaps Unmeasured

Our local resource audit directly verifies `28` public web and PDF sources from the `35`-resource syllabus. It marks `7` gated talks and blocked links as metadata only.

Modern evaluation benchmarks also cover narrow domains rather than unified physical control. WorldMark normalizes discrete camera and movement commands. Yet it does not yet test continuous torque-level robot manipulation.

Controlled filmed suites such as Physics-IQ Verified are costly to collect and cover a finite list of phenomena. One shared closed-loop benchmark across video, 3D scenes, physical robots, and scientific simulators remains an open community problem.
