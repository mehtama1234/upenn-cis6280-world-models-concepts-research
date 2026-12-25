---
id: "course_concept:cis6280-l08-latent-world-models-rssm"
title: "Latent World Models: RSSM, PlaNet, and Compact Imagined Rollouts"
source: "raw-material/extracted/lecture-08-latent-world-models.txt"
sha256: "e20fdfc95a17c014a2b9f3c531e8ec66290bef56bae46dd4c5bb6b5186a2b9ad"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Latent World Models: RSSM, PlaNet, and Compact Imagined Rollouts

A latent world model predicts the future inside a compact numerical code. It skips generating full camera pixels at every step, making imagined rollouts fast. Yet rolling forward blind without fresh camera views hits a sharp feedback limit. Tiny one-step errors compound rapidly across multi-step rollouts.

## Why Is a Single-Frame Image Code Not Enough to Predict Motion?

An observation code compresses one camera frame `o_t` into compact numbers. It can use continuous patch vectors or discrete codebook entries. A VQ-VAE picks the nearest codebook vector `k* = argmin ||v - e_k||^2`.

One still image cannot tell which way an object moves. Two video clips can end in the exact same frame while arriving from opposite directions. A predictive state must therefore carry temporal memory from earlier frames and actions.

## Why Does the RSSM Split Deterministic Memory from a Stochastic State?

In Lecture 4, linear-Gaussian models allowed exact Kalman updates. Real camera images and contact physics are nonlinear, making exact belief updates intractable.

PlaNet (2019) and Dreamer V1–V3 solve this with a Recurrent State-Space Model (RSSM). An RSSM divides its latent state into two linked parts:

- Deterministic memory `h_t = f_theta(h_{t-1}, u_{t-1}, a_{t-1})`: carries smooth motion history across many steps.
- Stochastic state `u_t`: captures real uncertainty when several futures are plausible.

This split runs cleanly in both real interaction and blind imagination. When a real frame `e_t` arrives, the model samples from posterior `q_phi(u_t | h_t, e_t)` to reset drift. When imagining blind without real frames, it samples from prior `p_theta(u_t | h_t)`. Joint ELBO training minimizes observation reconstruction NLL plus `beta D_KL(q || p)`.

Across Dreamer versions, this core evolved steadily:

- Dreamer V1 used continuous Gaussian stochastic states.
- Dreamer V2 and V3 switched to discrete categorical latents with KL balancing.
- Dreamer 4 adopted a block-causal Transformer, a causal video tokenizer, and shortcut forcing for fewer denoising steps.

## Why Do Latent World Models Choose Deterministic, Mixture, or Discrete Dynamics?

Three design families trade off speed, simplicity, and multi-outcome coverage:

- Deterministic latent dynamics: TD-MPC uses L2 EMA consistency plus reward and value heads. V-JEPA 2-AC freezes its encoder and uses L1 teacher forcing plus a two-step rollout loss. LeWorldModel trains jointly with MSE plus SIGReg.
- Probabilistic continuous dynamics: World Models (2018) pairs a VAE with an MDN-RNN predicting Gaussian mixtures `p(y | c) = sum pi_k N(y; mu_k, Sigma_k)`. RSSM adds recurrent memory and posterior resets.
- Discrete-token Transformers: IRIS quantizes frames via VQ-VAE. Photon-1 (106B total, 5B active parameters, 575M frames) uses 960 differential FSQ tokens per frame.

Discrete autoregressive models capture sharp multi-modal futures cleanly. However, generating `H` frames of `K` serial tokens requires `H * K` sequential steps.

## Why Do Tiny One-Step Errors Explode During Blind Multi-Step Rollouts?

During teacher forcing, training feeds recorded ground-truth codes at every step. That hides the distribution shift of free-running imagination, where no real frames arrive. Each predicted code feeds back into the next prediction.

This missing feedback is the root limit of blind rollouts. Lecture 8 proves it with an exact calculation. True motion obeys `x_{t+1} = x_t + a_t`, while a slightly biased model uses gain `g = 1.08` and predicts `x_hat_{t+1} = g x_hat_t + a_t`. Error grows as `e_{t+1} = g e_t + (g - 1) x_t`.

By step 12, one-step teacher-forced error is only `0.160`. Open-loop 12-step rollout error explodes to `5.823`, more than 36 times higher. Multi-step rollout losses, bounded horizons, and real observation resets keep this drift bounded.

## Why Can You Never Compare Raw Latent MSE Across Different Encoders?

Latent MSE depends entirely on the coordinate scale of the encoder. Dividing every feature vector by 10 cuts latent MSE by 100 without improving physical prediction.

Adding random sampling noise also never fixes systematic bias. A richer output distribution cannot recover details that the encoder already dropped. Honest tests must hold out full episodes and measure open-loop multi-step rollouts.

## A Concrete Worked Example

A robotics team trains a latent predictor on arm motions using one-step teacher forcing. Held-out single-step error stays near `0.160`, so logs look clean.

When rolled out blind for 12 steps, an 8 percent scale bias (`g = 1.08`) compounds every step. By step 12, predicted arm position drifts by `5.823` off the table. Adding multi-step rollout loss during training and running posterior resets `q_phi(u_t | h_t, e_t)` on real frames stops the runaway drift.

## What Would Prove This Explanation Wrong?

Hold out full unseen episodes and compare one-step teacher-forced error with `H`-step open-loop error from the same prefix. If multi-step rollout training and RSSM posterior resets fail to cut `H`-step drift, this explanation fails.

Also test a single-frame encoder with no memory on two clips ending in the same image from opposite motion directions. If it predicts both diverging futures accurately, temporal state is unnecessary.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-08-latent-world-models.txt` (pages 3–67, complete read).
- Key sections: observation codes, VQ-VAE, and opposite-motion ambiguity (pages 3–24), TD-MPC, V-JEPA 2-AC, LeWorldModel, and MDN-RNN (pages 27–44), RSSM, Dreamer V1–V4, IRIS, and Photon-1 (pages 45–59), and the `g = 1.08` step-12 error derivation (pages 60–67).
- Boundary: raw latent MSE is not comparable across encoders, and a latent world model needs a planner or policy to choose actions (Lectures 9 and 10).
