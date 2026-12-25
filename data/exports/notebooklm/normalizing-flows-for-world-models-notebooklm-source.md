---
title: "Why Scoring How Believable a Predicted Future Is Matters for Safe Planning"
topic: "normalizing-flows-for-world-models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Scoring How Believable a Predicted Future Is Matters for Safe Planning

Generating sharp video frames solves visual sampling, yet safe planning requires knowing transition probability.
Without an exact belief score, planners cannot tell valid physical branches apart from hallucinated shortcuts.
The 90-slide CIS 6280 Special Topic on Normalizing Flows for World Models explains how exact invertibility closes this information gap.

## Why do sample-only diffusion and variational models leave planners blind to hallucinations?

Variational Autoencoders optimize a lower bound (ELBO) rather than exact continuous density.
Diffusion and flow-matching models draw crisp visual samples.
Yet evaluating exact log p_theta(x_{t+1} | h_t, a_t) requires costly multi-step divergence integration.

During live planning, an optimizer tests thousands of candidate trajectories.
Without a cheap exact density score, the optimizer exploits out-of-distribution states where objects teleport.
Mode-averaging models also blur two valid physical branches into one impossible middle state.

## Why do triangular Jacobians make exact log-likelihood cheap in one pass?

Normalizing flows compose invertible layers mapping visual data x bijectively to Gaussian base noise z.
By the change-of-variables rule, log p(x) equals log p(z) plus the Jacobian log-determinant.
Computing a dense matrix determinant costs cubic time O(d^3) and fails at image scale.

Invertible affine coupling and autoregressive blocks (Real NVP, MAF, TARFlow, STARFlow) enforce triangular Jacobians.
A triangular determinant is simply the product of its diagonal entries.
Exact continuous log-likelihood evaluation therefore runs in one linear forward pass alongside exact sampling.

## Why did older normalizing flows struggle on high-dimensional visual data?

Natural images and video frames sit on thin, low-dimensional manifolds inside pixel space.
Fitting an exact continuous density directly onto a thin manifold drives density spikes toward infinity.
Gradients blow up and destabilize training.
For years, that instability caused normalizing flows to lag diffusion models on visual fidelity.

## Why do noise augmentation and Tweedie denoising stabilize scalable Transformer flows?

Modern autoregressive Transformer flows fix manifold instability with two coordinated steps.
First, training adds calibrated Gaussian noise so the continuous density stays smooth.
Second, sampling applies a Tweedie denoising step to project outputs cleanly back onto the image manifold.

This design closed the visual quality gap while preserving exact invertibility.
STARFlow (using 3 or more alternating autoregressive Transformer blocks) reaches image FID 2.40.
STARFlow-V scales to video at VBench scores of 78.67 and 79.70 with compute-optimal scaling.
STARFlow2 refines these scalable invertible architectures further.

## Why does plain likelihood matching still need inverse-dynamics geometry shaping?

Exact visual likelihood organizes latent coordinates around visual variance rather than robot actions.
Applying a normalizing flow directly to Push-T manipulation without action shaping reaches only 34% success.
Normalizing Flow World Models (NFWM) add inverse-dynamics geometry shaping to align coordinates with controllable actions.

That alignment lifts Push-T planning success from 34% to 86%.
On multimodal branching tasks such as Teleport and Flappy Bird, NFWM keeps branches sharp without mode averaging.
Its 6-step Flappy Bird collision readout reaches 0.97 versus 0.05 to 0.07 for baseline world models.

## Why does lowering visual FID not stop planner teleportation loopholes?

A sample-only generator can achieve very low FID and still mislead a planner.
Visual FID measures whether random forward samples look sharp on average.
It does not guarantee that a planner can evaluate the exact transition density of an arbitrary candidate state.
When an optimizer actively hunts for high-reward trajectories, it steers straight into uncalibrated low-density regions.
An invertible flow world model maps any candidate state straight back to base noise z in one pass.
Low-density teleports immediately receive extreme negative log-likelihood scores and get rejected.

## Why do invertible architectures still trail diffusion DiTs on 3D robotics tooling?

Strict invertibility imposes per-block architectural constraints and higher compute overhead per layer.
Large-scale 3D and 4D physical-robot pipelines also remain far more mature for latent diffusion DiTs.
The 90-slide special topic proves visual parity and Push-T/Flappy Bird control gains.
It does not yet establish full-scale 3D physical-robot superiority over diffusion WAMs.

## What did the deterministic verification lab measure?

Lab 07 (`lab07_normalizing_flow_ood_likelihood`) scored three candidate transition types using exact log-likelihood.
A valid multimodal branch scored -0.562.
An impossible mode-averaged middle scored -16.196, yielding a 15.633 margin against blurring.
An out-of-distribution teleport state scored -65.868, blocking planner hallucination exploits cleanly.

## What controlled test would disprove this explanation?

One direct experiment can falsify this exact-likelihood advantage.
Compare an exact-likelihood normalizing-flow world model against an equal-size diffusion model on OOD hallucination detection.
Test both models on multimodal collision branches as well.
If exact likelihood fails to flag teleports or preserve sharp branches better, density tractability does not aid planning.
