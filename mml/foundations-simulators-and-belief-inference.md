---
id: domain_synthesis:foundations-simulators-and-belief-inference
title: "Why Tracking Hidden State Requires Closed-Loop Belief Inference"
source: "research/deep-surveys/foundations-simulators-and-belief-inference.md"
source_sha256: "0b7bce7652699768ea4e28186b96888625df88550e916e1f4ddde89dcfa4a271"
inspection_scope: "complete_source_read"
fundamental_limit: "information"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Tracking Hidden State Requires Closed-Loop Belief Inference

A single camera frame never shows velocity, mass, or surface friction. Acting on raw noisy readings makes control jittery and blind to momentum. Running an open-loop physics model without fresh readings lets small errors compound into huge drift.

This brief draws on CIS 6280 Lectures 1–4 and handwritten linear-Gaussian state-space notes. It explains why closed-loop belief inference bounds error below both raw sensing and blind simulation.

## Why do raw sensor snapshots fail to capture physical state?

Real environments are partially observable. A camera or position encoder reports a noisy measurement, not the full hidden state governing future motion.

Differentiating two consecutive noisy position readings amplifies measurement jitter sharply. Raw finite differences produce wildly inaccurate speed estimates.

Waiting for a physical collision before updating an estimate fails on irreversible tasks. An agent needs a running probability belief over hidden variables before acting.

## Why does cross-covariance update hidden velocity from position alone?

A linear-Gaussian state-space model (LGSSM) pairs a forward dynamics step with a measurement update. Observability rank proves that a sequence of partial readings recovers unobserved variables such as velocity.

During prediction, the filter projects both the state mean and its uncertainty covariance forward. Position uncertainty and velocity uncertainty become correlated through the motion equations.

When a noisy position reading arrives, the filter computes the surprise between predicted and measured position. The Kalman gain weights prediction uncertainty against sensor noise.

In Lecture 4, `K1 = [3/4, 1/4]^T` uses that cross-covariance directly. A position-only measurement corrects hidden velocity automatically.

## Why do open-loop physics simulators drift away from reality?

An unanchored simulator predicts the next state using only internal equations and motor commands. Every tiny mismatch in drag, mass, or process noise accumulates step after step.

Executable physics simulators face five sim-to-real gap sources. These are sensing noise, unknown parameters, rigid-body approximations, 50–100 ms loop lag, and sharp contact jumps.

Without live sensor feedback, the state estimate never receives a correction. This creates an `information` limit: open-loop compute cannot replace missing measurements.

## Why does the verification lab confirm closed-loop filtering beats both extremes?

In `lab05_kalman_belief_filter` (`data/exports/lab-verification-results.json`), an agent tracks position under noisy measurements and drag mismatch:

- **Raw noisy sensing:** `0.4507` position RMSE.
- **Open-loop physics rollout:** `3.3985` position RMSE as unanchored errors compound.
- **Closed-loop Kalman belief filter:** `0.2208` position RMSE.

Blending dynamics predictions with fresh measurements cuts error roughly in half versus raw sensing. It also reduces error by more than 15x compared to blind rollout.

## Why does exact Gaussian belief filtering break on real robot contacts?

Exact Kalman recursion assumes linear dynamics, additive Gaussian noise, and one unimodal belief curve. Real physical scenes violate all three assumptions regularly.

Sharp contact-mode switches, such as a wheel hitting ice, split future motion into distinct slip regimes. High-dimensional camera frames also lack closed-form linear emission equations.

Tracking hidden state from raw video requires learned neural encoders or multimodal density models. Those extensions trade closed-form exactness for visual expressivity.

## Why does this transfer to warehouse rovers and how can it be disproved?

Consider a warehouse rover with `0.45 m` wheel-odometry jitter carrying shifting loads over 60 steps. Open-loop dead reckoning drifts because unknown load drag accumulates every tick.

A closed-loop filter bounds position error across the run. However, hitting an icy patch creates nonlinear multimodal slip that breaks linear Gaussian filters.

This claim would be disproved if an open-loop rollout matched or beat a closed-loop Kalman filter under process noise and drag mismatch. Lectures 1–4 do not establish exact closed-form inference on raw video without neural encoders.
