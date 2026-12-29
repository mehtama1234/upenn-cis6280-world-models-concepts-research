# Why Scoring How Believable a Predicted Future Is Matters for Safe Planning — Clean Companion Writeup

> **Domain:** `upenn-cis6280-world-models-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why is being able to score whether a predicted future is genuinely possible—not just draw a sharp picture—critical for planning?

Most video generators can draw a crisp next frame, but they cannot cheaply score how believable an arbitrary future state really is. That blind spot lets a planner chase impossible dream states or blur two distinct future branches together. A reversible flow model links scenes and simple noise through a clean two-way map so it can both draw sharp branches and compute an exact belief score in one pass. This exactness still faces higher layer overhead on huge 3D scenes.

## 2. 5-Rung Why-Ladder
1. **What changed:** Instead of relying on variational bounds (VAEs) or sample-only diffusion/flow-matching models, Transformer normalizing-flow world models (TARFlow, STARFlow, STARFlow-V, NFWM) stack invertible autoregressive blocks with triangular Jacobians, noise-augmented Tweedie denoising, and inverse-dynamics geometry shaping.
2. **Why it helps:** Exact invertibility gives closed-form continuous log-likelihoods in one forward pass while preserving sharp multimodal branches; adding inverse-dynamics geometry shaping aligns flow coordinates with controllable actions, lifting Push-T success from 34% to 86% and Flappy Bird 6-step collision readout to 0.97 (vs. 0.05-0.07).
3. **Why that matters:** Uncertainty-aware planning hits an information limit when a simulator cannot report how much data support backs a candidate transition, leaving planners blind to out-of-distribution hallucinations and multimodal branch likelihoods.
4. **Simple picture:** Picture a two-way translator who not only writes fluent sentences in a foreign language, but can also translate any candidate sentence straight back word-for-word to verify whether it is real or fabricated.
5. **What would disprove it:** If an exact-likelihood normalizing-flow world model cannot beat an equal-size diffusion world model at flagging out-of-distribution rollout hallucinations or preserving multimodal collision branches, then exact density tractability does not aid planning.

## 3. Analogy & Where It Breaks
- **Familiar example:** A currency inspector with an optical scanner that verifies whether any bill is authentic in one pass, compared to a sketch artist who can only draw realistic-looking bills by eye.
- **Where it breaks:** A currency scanner checks against one fixed official template, whereas a normalizing flow learns a continuous density over high-dimensional multimodal futures whose calibration still depends on training coverage and noise augmentation.

## 4. Active-Recall Transfer Check
- **Scenario:** A tabletop manipulation planner searches inside a generative simulator and occasionally discovers a fake action sequence where the simulator hallucinates the object teleporting straight to the target.
- **Question:** *How does an invertible exact-likelihood world model with inverse-dynamics shaping stop this teleportation exploit compared to a sample-only generator?*
- **Strong answer:** Explains that sample-only generators cannot cheaply evaluate the exact transition density of a candidate state, allowing planners to exploit hallucinations; an invertible flow world model scores exact transition likelihood in one pass to reject low-density teleports while inverse-dynamics shaping aligns latent directions with real actions.
- **Common misconception:** Claims lowering visual FID on a sample-only generator automatically prevents optimizers from exploiting low-density teleportation loopholes.
