---
title: "Why Predicting Scene Summaries Beats Predicting Every Pixel"
topic: "latent-world-models-and-jepa"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Predicting Scene Summaries Beats Predicting Every Pixel

A robot camera records every shadow, reflection, and background flicker in the room.
Yet the robot gripper only moves a few small objects.
This mismatch creates a core problem studied in CIS 6280 Lectures 6, 8, 9, and 10.

## Why does squared pixel error misdirect a capacity-limited world model?

Pixel-space world models minimize the squared difference between predicted and true future frames.
That loss weights every pixel equally, whether the robot can steer it or not.
In PushT manipulation (Lecture 6), background clutter weighs up to 90 times more than contact boundaries.
A finite-capacity network spends its weights memorizing lighting flicker and background texture.
Contact geometry between the pusher and the T-block gets starved of capacity.

This is a sharp proxy gap.
Minimizing pixel reconstruction error does not measure whether the model tracks controllable state.
When uncontrollable variance dominates the frame, pixel accuracy and control accuracy split apart.

## Why does action-conditioned latent prediction filter out distractor noise?

Yann LeCun's Joint-Embedding Predictive Architecture (JEPA) changes the prediction target.
Instead of decoding future states into raw pixels, an encoder outputs a compact latent vector.
A dynamics predictor forecasts the target embedding from the current latent state and action.

The loss never grades missing background textures.
So the encoder can discard uncontrollable lighting and clutter.
Action conditioning ensures the summary keeps every variable that responds to motor commands.
V-JEPA 2-AC, DINO-WM, and LeWorldModel plan directly inside these compact spaces.

## Why does predicting in latent space create a collapse failure mode?

Pixel reconstruction blocks constant outputs because real images differ from each other.
Removing the pixel decoder lets the encoder and predictor cheat together.
If the encoder maps every image to one constant vector, prediction loss hits zero.
That collapsed model carries zero information and cannot guide any action.

## Why do EMA teachers, VICReg, and SIGReg stop representation collapse?

Non-contrastive latent models prevent collapse using structural balance rules.
BYOL and DINO update the target encoder as an exponential moving average (EMA) of the context encoder.
DINO also applies centering and sharpening so outputs stay spread across features.
VICReg penalizes low feature variance and high pairwise covariance directly.
SIGReg (in LeJEPA) enforces 1D Gaussian projections along random axes.
That cuts regularization cost from O(BM^2) down to O(BMK).

## Why do RSSM architectures split latent state into deterministic and stochastic parts?

Physical environments are partially observable and contain real randomness.
PlaNet and Dreamer V1 through V4 use a Recurrent State-Space Model (RSSM) to handle both.
The deterministic path h_t carries memory across time to track hidden speed.
The stochastic state u_t captures uncertainty across future outcomes.
During training, an observation-grounded posterior corrects the state using real frames.
During imagination, an observation-free prior rolls forward without waiting for sensors.

## Why does open-loop latent rollout error still compound across long horizons?

Every learned transition step adds a small residual error.
In open-loop rollouts, each flawed prediction becomes the next input.
Lecture 8 quantifies this drift under an error gain of g = 1.08.
One-step error stays at 0.160, yet step-12 rollout error climbs to 5.823.

This drift also drives how agents plan inside latent models.
Online CEM search (Lecture 9) runs I x N x M x H rollouts per tick.
For example, LeWM runs N = 300 candidates, Ne = 30 elites, and H = 5 across 30 rounds.
Dreamer (Lecture 10) amortizes that search by training actor and critic networks in imagination.
It attaches a terminal value V_psi(x_H) to prevent short-horizon traps.
In Lecture 10's H = 2, gamma = 0.9 case, Plan A scores 5.0 while Plan B reaches 8.1.

## What did the deterministic verification lab measure?

Lab 01 (`lab01_latent_jepa`) tested pixel reconstruction against action-conditioned latent prediction under heavy noise.
Distractor variance stood at 18.61 times the controllable state variance.
The pixel reconstruction model captured 0 of 2 controllable dimensions and hit 1.0 planning MSE.
The action-conditioned JEPA model captured 2 of 2 controllable dimensions and hit 0.0001 planning MSE.

## Why can latent-only models fail in deployment, and what disproves this model?

Latent predictors cannot render human-auditable video without a separate visual decoder.
They also fail if the encoder drops a tiny contact edge needed for grasping.
Planners can also exploit hallucinated regions inside an uncalibrated latent space.
Local course sources cover PushT, Reacher, and Minecraft/Atari, not safety-audited 3D human-in-the-loop robots.

One controlled experiment can disprove this explanation.
Add high-variance random background flicker to a manipulation task and compare equal-capacity models.
If an action-conditioned JEPA planner degrades as sharply as a pixel predictor, latent prediction is not filtering noise.
