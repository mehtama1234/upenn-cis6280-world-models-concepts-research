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
