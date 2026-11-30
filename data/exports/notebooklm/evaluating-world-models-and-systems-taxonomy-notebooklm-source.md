# upenn-cis6280-world-models-concepts-research — Why Pretty Video Scores Lie About Whether a World Model Understands Physics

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

---

# Why Pretty Video Scores Lie About Whether a World Model Understands Physics

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** pretty, score, obey, choice, split

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can a world simulator win visual beauty tests while still failing real physics and decision-making tasks?

Standard video scores grade how pretty a clip looks, not whether objects obey real physical rules. Today's systems face a sharp split. Video renderers look crisp but forget hidden objects, while 3D simulators hold shape intact yet starve for data. Latent planners guide choices fast but hide visual mistakes. Judging any world model requires testing real choices and physical rules, unless you only want short decorative clips.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Instead of ranking world models by visual FID or open-loop replay accuracy, World Labs' Functional Taxonomy (Renderers vs. Simulators vs. Planners) and CIS 6280's evaluation capstone separate visual realism from closed-loop decision utility, counterfactual reactivity (e.g., GAIA-4 vs. world-on-rails), and physical conservation.
2. **Why it helps:** Separating visual rendering quality from persistent 3D state, counterfactual responsiveness, and downstream control success exposes exact failure modes—such as shrinking objects, non-reactive traffic, or planner exploits—that aesthetic scores conceal.
3. **Why that matters:** Aesthetic video benchmarks create a classic incentive_or_proxy_gap: optimizing models for photorealistic frames rewards surface polish while leaving physical permanence, causal intervention, and control utility broken.
4. **Simple picture:** Picture judging a new bridge by how shiny the paint looks in a glossy photo instead of driving a heavy truck across it to test whether the beams hold.
5. **What would disprove it:** If world models ranked highest on visual-aesthetics leaderboards consistently rank highest on counterfactual intervention tests, 3D object permanence, and real-robot closed-loop task success, then the visual-fidelity proxy gap is overstated.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Testing a pilot flight simulator by checking whether the plane genuinely stalls at steep climb angles rather than judging how realistic the painted clouds look.
- **Where the analogy breaks:** Aviation simulators share one standardized cockpit control interface and known aerodynamics, whereas general AI world models span incompatible interfaces (2D video, 3D worlds, driving sensors, living cells, robot torques) with no single universal physics metric.
- **Boundary / counterexample:** If an application only needs short creative video previews with zero physical or control stakes, visual aesthetics alone may suffice; the proxy gap bites whenever decisions depend on physical truth.
- **Transfer puzzle:** An autonomous-driving team compares Simulator A (top aesthetic video score, replaying nearby cars on fixed rails) against Simulator B (slightly less glossy visuals, but nearby drivers brake or swerve counterfactually when the ego car changes lanes). *Which simulator gives trustworthy safety validation for a new lane-change planner, and why does Simulator A's visual score mislead the team?*
  - *Strong answer:* Selects Simulator B because aesthetic scores measure surface polish rather than counterfactual reactivity (incentive_or_proxy_gap); Simulator A's world-on-rails traffic cannot test how real drivers respond when the ego car deviates from recorded logs.
  - *Common misconception:* Chooses Simulator A assuming photorealistic frames automatically guarantee realistic closed-loop driving validation.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **World Labs Functional Taxonomy (Renderers vs. Simulators vs. Planners)** (Separating pretty video generators from persistent 3D simulators and fast control planners), **Closed-Loop Decision Utility & Counterfactual Reactivity** (Testing whether the simulator reacts honestly when an agent makes a different choice), **Visual-Fidelity Proxy Gap** (Scoring top marks on pretty pictures while breaking basic physical laws)
- **Source:** `research/deep-surveys/evaluating-world-models-and-systems-taxonomy.md` (SHA-256: `db8042f88f7288cf…`)
- **What proof does not establish:** Synthesizes 28 directly inspected CIS 6280 external resources (with 7 video/gated links honestly marked metadata_only); unified cross-domain closed-loop world-model benchmarks remain an active open problem.
