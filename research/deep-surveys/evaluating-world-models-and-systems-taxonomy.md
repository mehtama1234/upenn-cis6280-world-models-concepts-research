# Why Visual Fidelity Scores Mislead World-Model Selection Across Real Control Tasks

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `analysis/survey/syllabus-and-resources-survey.md` & `analysis/survey/taxonomy.json`
  - `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
  - `raw-material/resources/fetched/from-words-to-worlds-fei-fei-li.txt`
  - `raw-material/resources/fetched/genie-google-deepmind.txt`, `marble-world-labs.txt`, `gaia-4-wayve.txt`, `aido-cell-simulator-genbio-ai.txt`, `daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`

**Why do world models that score highest on visual sharpness often fail worst when an agent uses them to choose physical actions?**

## 1. World Labs Functional Taxonomy: Renderers vs. Simulators vs. Planners
Synthesizing the 35 syllabus resources exposes one central architectural fault line highlighted by World Labs' *A Functional Taxonomy of World Models*:
- **Renderers (such as Genie):** Use abundant 2D internet video to synthesize interactive visual rollouts, but lack persistent 3D state and physical conservation guarantees.
- **Persistent 3D and Multi-Scale Simulators (such as Marble, GAIA-4, and AIDO Cell Simulator):** Maintain coherent spatial geometry, multi-agent driving counterfactuals (*world-on-rails* vs. reactive counterfactuals in GAIA-4), or multi-scale cellular perturbation dynamics (AIDO Cell), but face acute 3D and scientific data scarcity.
- **Planners and Latent Control Models (such as DreamerV3, DayDreamer, V-JEPA 2, and DINO-WM):** Predict compact task-relevant state for fast decision-making on real hardware, but risk model exploitation and lack photorealistic visual auditability.

## 2. The Capstone Problem: Why Visual Fidelity Lies
CIS 6280 explicitly reserves its capstone discussion for evaluating world models on utility, reliability under shift, and open problems:
- **Visual-Quality Proxy Gap:** Standard video-generation scores (FID, aesthetic preference, open-loop replay) reward sharp textures even when objects shrink (violating mass conservation), vanish behind occluders, or ignore action switches. In `lab08_visual_proxy_vs_physics_eval`, picking a world model by visual aesthetics selects a glossy 2D renderer (`31.0%` closed-loop success) instead of a physically grounded 3D world-action model (`92.0%` closed-loop success), losing `61.0` percentage points to the visual-proxy gap.
- **Closed-Loop Decision Utility:** A world model is only as useful as the decisions it supports. Evaluating utility requires testing counterfactual interventions (what happens when the agent deviates from recorded logs?), multi-step rollout stability, physical conservation, and out-of-distribution reliability.

## 3. Cross-Domain Convergence Across the 8 Landmark Systems
Across the 8 systems featured on the CIS 6280 syllabus (*DreamerV3, V-JEPA 2, Genie, Marble, GAIA-4, AIDO Cell Simulator, DayDreamer, DINO-WM*), no single system solves all three axes simultaneously—visual realism, 3D/physical persistence, and millisecond closed-loop control—explaining why current research is converging toward hybrid 3D, latent, and action-conditioned architectures.

## 4. What Evidence Does Not Establish
Our local resource catalog verifies 28 public web and PDF resources directly while honestly flagging 7 video/gated talks and blocked URLs as `metadata_only`; standardized cross-domain closed-loop benchmarks unifying video, 3D, robotics, and scientific simulators remain an open community problem.
