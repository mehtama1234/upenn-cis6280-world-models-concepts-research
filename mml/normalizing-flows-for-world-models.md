---
id: domain_synthesis:normalizing-flows-for-world-models
title: "Why Exact Likelihood Scoring Stops Planners From Exploiting Hallucinations"
source: "research/deep-surveys/normalizing-flows-for-world-models.md"
source_sha256: "934ee0265cf74cce8c953f00fbfaf101e2f5b619e055f2fe1038182bd20c1403"
inspection_scope: "complete_source_read"
fundamental_limit: "information"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Exact Likelihood Scoring Stops Planners From Exploiting Hallucinations

Most generative video world models draw sharp future frames, yet cannot cheaply score how probable a candidate state is. That blind spot lets optimizers chase impossible hallucinations or blur distinct future branches.

This brief draws on the 90-slide CIS 6280 Special Topic on Normalizing Flows for World Models. It explains why exact invertible density scoring protects planning.

## Why do sample-only generators leave planners blind to hallucinations?

Diffusion and flow-matching models generate crisp samples, yet exact continuous log-likelihood needs costly ODE divergence integration. Variational autoencoders (VAEs) supply only a loose lower bound.

This creates an `information` limit during planning. Without a cheap exact density score, an optimizer cannot separate real training support from out-of-distribution hallucinations.

Mean-squared error predictors fail differently. When a block can slip left or right equally, MSE averages both branches into an impossible blurred middle.

## Why do triangular Jacobians make exact density scoring cheap?

Autoregressive Transformer normalizing flows—TARFlow, STARFlow, STARFlow-V, and NFWM—stack invertible blocks with triangular Jacobians. Under exact change of variables, the log-determinant costs only a diagonal sum in one pass.

Because the map between data and base Gaussian noise is strictly one-to-one and reversible, the model draws sharp branches and evaluates exact log-likelihood immediately.

Noise-augmented negative log-likelihood training paired with Tweedie denoising closes the historical visual quality gap. STARFlow hits FID `2.40`, and STARFlow-V reaches VBench `78.67` and `79.70`.

## Why does inverse-dynamics geometry shaping lift control success?

Exact density alone does not guarantee that latent coordinates align with controllable physical actions. NFWM adds inverse-dynamics geometry shaping so nearby flow coordinates match real action transitions.

That alignment delivers sharp gains in the Special Topic benchmarks. Push-T manipulation success rises from `34%` to `86%`. Flappy Bird 6-step collision readout climbs to `0.97` versus `0.05`–`0.07` baselines.

## Why does the verification lab confirm exact branch separation?

In `lab07_normalizing_flow_ood_likelihood` (`data/exports/lab-verification-results.json`), an exact-likelihood flow scores three candidate future states:

- **Valid multimodal branch:** log-likelihood `-0.562`.
- **Impossible mode-averaged blur:** log-likelihood `-16.196` (margin `15.633` below valid branches).
- **Out-of-distribution teleport:** log-likelihood `-65.868`.

Exact density scoring rejects blurred averages and hallucinated teleports in one forward pass. Planners gain a direct numerical guard against impossible states.

## Why do invertible flow world models still face scaling limits?

Invertible autoregressive blocks enforce stricter structural constraints than unconstrained diffusion Transformers (DiTs). They carry higher per-layer overhead and have less mature tooling for large-scale 3D robotics.

Exact likelihood calibration also depends on training data coverage and the chosen noise-augmentation scale.

Out-of-support transitions still require empirical calibration checks before deployment.

## Why does this transfer to tabletop planning and how can it be disproved?

Consider a tabletop planner that finds a fake action sequence making a sample-only simulator teleport an object to the target. Lowering visual FID on a sample-only model will not block that loophole.

An invertible flow world model with inverse-dynamics shaping rejects low-density teleports in one pass. It also aligns latent directions with real physical moves.

This claim would be disproved if an exact-likelihood flow failed to beat an equal-size diffusion model at flagging hallucinations or preserving multimodal branches.

The 90-slide Special Topic does not establish 3D robot superiority over diffusion WAMs. Large-scale 3D physical robotics benchmarks remain open.
