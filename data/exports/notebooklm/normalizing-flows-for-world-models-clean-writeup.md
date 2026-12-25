---
title: "Why Scoring How Believable a Predicted Future Is Matters for Safe Planning"
topic: "normalizing-flows-for-world-models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Scoring How Believable a Predicted Future Is Matters for Safe Planning

Most generative video models draw crisp future frames.
Yet they cannot cheaply score whether a candidate future state is genuinely possible.
When a planner searches inside such a simulator, that blind spot creates a hazard.
An optimizer can chase fake dream states where objects teleport straight to the target.

## Why is drawing a sharp sample not enough for safe planning?

Diffusion and flow-matching models sample sharp futures well.
However, computing exact transition probabilities takes costly multi-step integration.
Without a fast belief score, a planner cannot separate real physics from out-of-distribution hallucinations.
Nor can it cleanly separate two valid branches—such as a block slipping left or right—from an impossible blurred middle.

Our deterministic lab tested exact log-likelihood scoring across all three cases.
A valid multimodal branch scored -0.562.
An impossible mode-averaged middle scored -16.196, creating a 15.633 margin against blurring.
An out-of-distribution teleport scored -65.868, letting the planner reject it immediately.

## Why can Normalizing Flows compute exact belief scores in one pass?

Normalizing flows build a strictly reversible, one-to-one map between data and Gaussian noise.
Autoregressive Transformer flows (TARFlow, STARFlow, STARFlow-V) stack invertible blocks with triangular Jacobians.
A triangular matrix determinant equals the product of its diagonal entries.
Exact change-of-variables log-likelihood therefore runs in one forward pass.
The same reversible map both draws sharp branches and scores any candidate state.

## Why did modern Transformer flows close the visual quality gap with diffusion?

Older normalizing flows broke on raw images because images lie on thin manifolds.
STARFlow and STARFlow-V add calibrated noise during likelihood training and apply Tweedie denoising at output.
That recipe stabilizes training while keeping exact invertibility intact.
STARFlow reaches image FID 2.40, and STARFlow-V reaches VBench scores of 78.67 and 79.70.

## Why does NFWM add inverse-dynamics geometry shaping for robot planning?

Plain visual likelihood does not automatically align latent axes with robot actions.
Normalizing Flow World Models (NFWM) add inverse-dynamics geometry shaping to align coordinates with control.
In the 90-slide CIS 6280 Special Topic, this lifts Push-T success from 34% to 86%.
On Flappy Bird branching, NFWM reaches 0.97 6-step collision readout versus 0.05 to 0.07 baselines.

## Why do normalizing-flow world models still face limits?

Invertible layers carry higher per-block structural overhead than unconstrained diffusion transformers.
Large-scale 3D and physical-robot tooling also remains earlier than latent diffusion DiTs.

One direct experiment can disprove this explanation.
Compare an exact-likelihood normalizing-flow model against an equal-size diffusion model on hallucination detection.
If exact likelihood fails to catch teleports or preserve sharp branches better, density tractability does not aid planning.
