# Why Scoring How Believable a Predicted Future Is Matters for Safe Planning

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** draw, score, reverse, branch, real

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why is being able to score whether a predicted future is genuinely possible—not just draw a sharp picture—critical for planning?

Most video generators can draw a crisp next frame, but they cannot cheaply score how believable an arbitrary future state really is. That blind spot lets a planner chase impossible dream states or blur two distinct future branches together. A reversible flow model links scenes and simple noise through a clean two-way map so it can both draw sharp branches and compute an exact belief score in one pass. This exactness still faces higher layer overhead on huge 3D scenes.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Instead of relying on variational bounds (VAEs) or sample-only diffusion/flow-matching models, Transformer normalizing-flow world models (TARFlow, STARFlow, STARFlow-V, NFWM) stack invertible autoregressive blocks with triangular Jacobians, noise-augmented Tweedie denoising, and inverse-dynamics geometry shaping.
2. **Why it helps:** Exact invertibility gives closed-form continuous log-likelihoods in one forward pass while preserving sharp multimodal branches; adding inverse-dynamics geometry shaping aligns flow coordinates with controllable actions, lifting Push-T success from 34% to 86% and Flappy Bird 6-step collision readout to 0.97 (vs. 0.05-0.07).
3. **Why that matters:** Uncertainty-aware planning hits an information limit when a simulator cannot report how much data support backs a candidate transition, leaving planners blind to out-of-distribution hallucinations and multimodal branch likelihoods.
4. **Simple picture:** Picture a two-way translator who not only writes fluent sentences in a foreign language, but can also translate any candidate sentence straight back word-for-word to verify whether it is real or fabricated.
5. **What would disprove it:** If an exact-likelihood normalizing-flow world model cannot beat an equal-size diffusion world model at flagging out-of-distribution rollout hallucinations or preserving multimodal collision branches, then exact density tractability does not aid planning.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A currency inspector with an optical scanner that verifies whether any bill is authentic in one pass, compared to a sketch artist who can only draw realistic-looking bills by eye.
- **Where the analogy breaks:** A currency scanner checks against one fixed official template, whereas a normalizing flow learns a continuous density over high-dimensional multimodal futures whose calibration still depends on training coverage and noise augmentation.
- **Boundary / counterexample:** Invertible architectures carry higher per-block structural constraints and currently have less mature large-scale 3D/robotics tooling than latent diffusion DiTs.
- **Transfer puzzle:** A tabletop manipulation planner searches inside a generative simulator and occasionally discovers a fake action sequence where the simulator hallucinates the object teleporting straight to the target. *How does an invertible exact-likelihood world model with inverse-dynamics shaping stop this teleportation exploit compared to a sample-only generator?*
  - *Strong answer:* Explains that sample-only generators cannot cheaply evaluate the exact transition density of a candidate state, allowing planners to exploit hallucinations; an invertible flow world model scores exact transition likelihood in one pass to reject low-density teleports while inverse-dynamics shaping aligns latent directions with real actions.
  - *Common misconception:* Claims lowering visual FID on a sample-only generator automatically prevents optimizers from exploiting low-density teleportation loopholes.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Triangular Jacobian & Exact Change of Variables** (A reversible two-way map whose exact belief score costs only a diagonal product), **STARFlow / STARFlow-V (Tweedie Denoising)** (Scalable Transformer flows achieving FID 2.40 and VBench 78.67/79.70), **NFWM Inverse-Dynamics Geometry Shaping** (Aligning reversible flow space with actions to lift Push-T from 34% to 86% and Flappy Bird readout to 0.97)
- **Source:** `research/deep-surveys/normalizing-flows-for-world-models.md` (SHA-256: `934ee0265cf74cce…`)
- **What proof does not establish:** Grounded in the 90-slide CIS 6280 Special Topic on Normalizing Flows for World Models; does not establish full-scale 3D/4D physical-robot superiority over diffusion WAMs.
