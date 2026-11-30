# Deep Survey: Evaluating World Models & the 35-Resource Systems Taxonomy

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `analysis/survey/syllabus-and-resources-survey.md` & `analysis/survey/taxonomy.json`
> - `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
> - `raw-material/resources/fetched/from-words-to-worlds-fei-fei-li.txt`
> - `raw-material/resources/fetched/genie-google-deepmind.txt`, `marble-world-labs.txt`, `gaia-4-wayve.txt`, `aido-cell-simulator-genbio-ai.txt`, `daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`

## 1. World Labs Functional Taxonomy: Renderers vs. Simulators vs. Planners
Synthesizing the 35 syllabus resources exposes one central architectural fault line highlighted by World Labs' *A Functional Taxonomy of World Models*:
- **Renderers (e.g., Genie):** Leverage abundant 2D internet video to synthesize interactive visual rollouts, but lack persistent 3D state and physical conservation guarantees.
- **Persistent 3D / Multi-Scale Simulators (e.g., Marble, GAIA-4, AIDO Cell Simulator):** Maintain coherent spatial geometry, multi-agent driving counterfactuals (*world-on-rails* vs. reactive counterfactuals in GAIA-4), or multi-scale cellular perturbation dynamics (AIDO Cell), but face acute 3D/scientific data scarcity.
- **Planners & Latent Control Models (e.g., DreamerV3, DayDreamer, V-JEPA 2, DINO-WM):** Predict compact task-relevant state for fast decision-making on real hardware, but risk model exploitation and lack photorealistic visual auditability.

## 2. The TBD Capstone Problem: Why Visual Fidelity Lies
CIS 6280 explicitly reserves its capstone discussion for *"Evaluating World Models: Utility, Robustness, and Open Problems"*:
- **Visual-Quality Proxy Gap:** Standard video-generation scores (FID, aesthetic preference, open-loop replay) reward sharp textures even when objects shrink (violating mass conservation), vanish behind occluders, or ignore action switches.
- **Closed-Loop Decision Utility:** A world model is only as useful as the decisions it supports. Evaluating utility requires testing counterfactual interventions (what happens when the agent deviates from recorded logs?), multi-step rollout stability, physical conservation, and out-of-distribution robustness.

## 3. Cross-Domain Convergence Across the 8 Landmark Systems
Across the 8 systems featured on the CIS 6280 syllabus (*DreamerV3, V-JEPA 2, Genie, Marble, GAIA-4, AIDO Cell Simulator, DayDreamer, DINO-WM*), no single system solves all three axes simultaneously—visual realism, 3D/physical persistence, and millisecond closed-loop control—explaining why frontier research is converging toward hybrid 3D/latent/action-conditioned architectures.

## 4. What Evidence Does Not Establish
Our local resource catalog verifies 28 public web/PDF resources directly while honestly flagging 7 video/gated talks and blocked URLs as `metadata_only`; standardized cross-domain closed-loop benchmarks unifying video, 3D, robotics, and scientific simulators remain an open community problem.
