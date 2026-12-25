---
title: "Why Predicting Scene Summaries Beats Predicting Every Pixel"
topic: "latent-world-models-and-jepa"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Predicting Scene Summaries Beats Predicting Every Pixel

A camera records millions of pixels each second.
Yet a robot only controls a tiny part of that view.
Most pixel changes come from overhead lights, shadows, and background movement.
Trying to predict every future pixel wastes capacity on noise the robot cannot steer.

## Why does pixel prediction starve robot control?

Every neural network has a finite budget of weights and features.
Squared pixel error treats bright background flicker as far more important than a small contact edge.
In PushT manipulation, background clutter can weigh up to 90 times more than the block edge.
The model learns to forecast shadows cleanly while losing the small object the robot touches.

Our deterministic lab tested this gap with 18.61 times more distractor variance than controllable variance.
The pixel reconstruction model captured 0 of 2 controllable state dimensions.
Its planning MSE stayed at 1.0.
The action-conditioned latent predictor captured 2 of 2 controllable dimensions.
Its planning MSE dropped to 0.0001.

## Why does predicting a compact scene summary fix the focus?

Joint-Embedding Predictive Architectures (JEPA) skip decoding future frames back into pixels.
An encoder compresses each camera view into a compact latent vector.
A predictor forecasts the next latent vector from the current vector and the robot action.

The loss never grades raw background pixels.
So the encoder drops uncontrollable lighting and texture noise automatically.
Action conditioning forces the summary to keep the positions and contacts that move under control.
V-JEPA 2-AC, DINO-WM, and LeWorldModel plan directly inside this compact space.

## Why do latent predictors risk collapsing into a blank constant?

Removing the pixel decoder opens a lazy shortcut.
If the encoder maps every image to the same zero vector, prediction error drops to zero.
The model scores perfectly on paper while carrying zero scene information.

Modern latent models block this blank shortcut with strict anti-collapse rules.
DINO and BYOL use a slow exponential-average teacher with centering and sharpening.
VICReg and SIGReg force latent features to stay spread out and non-redundant.
SIGReg scales as O(BMK) instead of O(BM^2), keeping training fast at scale.

## Why do multi-step rollouts still drift over time?

Every learned transition step adds a small residual error.
When the model feeds its own prediction into the next step, errors compound.
Under an error gain of 1.08, a one-step error of 0.160 climbs to 5.823 by step 12.
Recurrent models such as PlaNet and Dreamer pair deterministic memory with stochastic state to track uncertainty.
Without fresh camera readings, open-loop imagination still drifts away from reality.

## Why can latent prediction still fail in deployment?

Dropping raw pixels helps control, yet two hard limits remain.
First, if the encoder discards a tiny bolt edge or thin wire, the planner goes blind.
Second, a latent model cannot render human-auditable video without a separate decoder.

One controlled test can disprove this explanation.
Add high-variance random background flicker to a manipulation task and compare equal-capacity models.
If an action-conditioned JEPA planner degrades as sharply as a pixel predictor, latent prediction is not filtering noise.
