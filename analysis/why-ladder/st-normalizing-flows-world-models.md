---
title: "Normalizing Flows for Exact-Likelihood World Models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/special-topic-normalizing-flows-world-models.txt"
sha256: "9d872a98ad94f355a236695e9ef16f70dad726b8262d300aa5b45f0909d5fd78"
inspection_scope: "complete_source_read"
---

# Normalizing Flows for Exact-Likelihood World Models

When one action leads to two valid futures, squared-error predictors blur them into an impossible middle. Normalizing flows avoid that blur by mapping scenes reversibly to simple noise and scoring exact probabilities. Even then, exact likelihood alone cannot measure goal distance, exposing a sharp proxy gap.

## Why Do Squared-Error Predictors Blur Branching Futures and Erase Rare Dangers?

A deterministic mean-squared-error (MSE) predictor outputs the average of all valid next states. When an object can branch left or right, the average lands in an empty middle. That middle state never happens in reality. Over multi-step rollouts, averaging also washes out rare safety cues.

In `lab07_normalizing_flow_ood_likelihood`, a valid branch scores -0.562 log-likelihood. The impossible blurred mean drops to -16.196, a 15.633 margin. An out-of-distribution teleport drops even further to -65.868.

On Flappy Bird (p. 79), a frozen death-signal probe across 6-step rollouts stays at 0.97 accuracy (10/10 past the first pipe) for Normalizing Flow World Models (NFWM). Under MSE+SIGReg, that same readout collapses to 0.05–0.07.

## Why Can Reversible Layers Compute Exact Continuous Probability in One Pass?

A normalizing flow maps visual data $x$ to simple Gaussian noise $z$ through an invertible map. By the change-of-variables rule, exact density needs two terms. It needs the base density of $z$ and how much the map stretches local volume (the Jacobian determinant).

Computing a general Jacobian determinant is slow. Affine coupling layers (Real NVP) and autoregressive flows (MAF, TARFlow) keep each layer's Jacobian triangular. Its log-determinant shrinks to a fast sum of scale outputs, $-\sum s_j(x_A)$. Training then scores exact continuous likelihood in one parallel pass, unifying discrete text and continuous vision.

## Why Does Continuous Likelihood Cheat Without a Fixed Noise Scale?

Continuous density has a subtle loophole on finite training sets (pp. 44–48). Because density can grow infinitely tall at a single point, an unsmoothed model cheats. It builds razor-thin spikes on training examples and ignores everything between them.

TARFlow (ICML 2025) closes that loophole by adding Gaussian noise at a chosen finite scale $\sigma$. After sampling, one score-based Tweedie cleanup step removes that known noise. STARFlow (NeurIPS 2025, Proposition 1) proves that stacking 3 or more alternating-order causal Transformer blocks gives universal approximation.

## Why Do Modern Flow Models Split Shallow Reversible Blocks From a Deep Prior?

Autoregressive flows score likelihood in parallel during training. Sampling, however, runs sequentially token by token. Putting a giant Transformer inside every reversible block makes sampling slow.

STARFlow (ImageNet $256^2$ FID 2.40 at 1.4B parameters) and STARFlow-V (CVPR 2026) split the work. Shallow reversible blocks act as a lossless continuous tokenizer. One deep causal autoregressive prior then models global structure. STARFlow2 (NeurIPS 2026) extends this single likelihood rule to interleaved text and visual tokens.

## Why Does Exact Likelihood Alone Still Fail Robot Planning Without Inverse Dynamics?

An invertible flow keeps every visible pixel detail intact. Yet pixel likelihood does not measure which states are easy for a robot to reach. Two scenes can sit close in density while needing very different robot moves.

NFWM (pp. 64–79) pairs exact conditional likelihood with an inverse-dynamics head. That head predicts action embeddings from neighboring latents. It shapes latent distances around actual action progress for Cross-Entropy Method (CEM) planning.

On Push-T (p. 71), planning hits 86% with both terms. Removing inverse dynamics drops success to 34%. Removing exact likelihood drops success to 28%. NFWM also reaches 36.0% Top-1 action ranking on LIBERO (vs 26.04% random) and 77.37 ± 9.28 return on Atari Boxing.

## Why Do Sequential Flows Still Trail Parallel Samplers on Speed and Visual Benchmarks?

Normalizing flows are not a free lunch at equal compute (pp. 56, 74, 83–87). Sequential token-by-token sampling lags behind parallel flow-matching integration in wall-clock speed. On VBench, STARFlow-V scores 78.67 / 79.70, trailing non-causal diffusion models Wan2.1 (83.69) and CogVideoX (80.91).

Teleport branch fidelity also reaches only 22/50 valid samples so far. Even video benchmarks carry proxy traps: Video-Index retains 96% of its median score after frame shuffling (p. 87).

## A Concrete Worked Example

Suppose an ICU simulator predicts 6 hours of patient vitals under a chosen drug dose. Trained with squared error on compressed states, it draws smooth averages that miss sudden blood-pressure crashes. Switching to pure density preserves crash branches, yet planners still cannot rank doses by distance to health.

A noise-smoothed invertible flow preserves both branching vitals and rare crash signals across 6 steps. Adding an inverse-dynamics objective aligns latent distance with actual drug effects. Planners can then rank treatments accurately.

## Plain-Word Glossary

- **Triangular Jacobian Log-Determinant:** Fast exact volume correction ($-\sum s_j(x_A)$) for affine coupling and autoregressive flows.
- **Noise-Augmented Likelihood + Tweedie:** Smoothing data at scale $\sigma$ to block spikes, then running one cleanup step.
- **TARFlow / STARFlow / STARFlow-V:** Causal Transformer flows splitting shallow reversible blocks from a deep autoregressive prior.
- **NFWM + Inverse Dynamics:** Invertible world model pairing exact conditional density with action-shaped latent geometry.
- **Multimodal Signal Survival:** Keeping distinct branches and rare failure cues alive across multi-step rollouts.

## What Would Prove This Explanation Wrong?

First, train an NFWM without the inverse-dynamics loss and test Push-T planning. If it still hits 86%, the geometry-shaping claim fails. Second, if a deterministic MSE+SIGReg predictor preserves multimodal Teleport branches and the 0.97 6-step Flappy Bird death readout without invertible density, exact likelihood is unnecessary.

## Sources and Boundaries

- **Source:** `raw-material/extracted/special-topic-normalizing-flows-world-models.txt`.
- **Spans:** Pages 24–27 (unified likelihood); pages 28–43 (Real NVP, triangular Jacobians, TARFlow); pages 44–48 (noise smoothing, Tweedie, Proposition 1); pages 49–62 (STARFlow, STARFlow-V $N_{\text{opt}} \propto C^{0.64\text{--}0.65}$, STARFlow2); pages 64–79 (NFWM Push-T 86%, Teleport 22/50, LIBERO 36.0% vs 26.04% random, Atari Boxing 77.37 ± 9.28, Flappy Bird 0.97); pages 83–87 (open questions, Video-Index 96% after frame shuffling).
- **Labs:** `lab07_normalizing_flow_ood_likelihood` in `data/exports/lab-verification-results.json`.
- **Boundaries:** TARFlow, STARFlow, STARFlow-V, and STARFlow2 are published; NFWM and NF-CoT are ongoing work. Gaps remain in STARFlow-V VBench (78.67 / 79.70 vs Wan2.1 83.69, CogVideoX 80.91), Teleport fidelity (22/50), and sequential latency (pp. 56, 74, 83–84).
