---
title: "How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators"
topic: "foundations-simulators-and-belief-inference"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators

A single camera snapshot never shows how fast an object moves.
Nor does it reveal hidden mass or surface friction.
Waiting to strike a stacked tower before reacting causes irreversible collapse.
To act safely, an agent must infer hidden state from noisy partial readings.

## Why does acting on raw sensor readings fail?

Physical sensors add measurement jitter and omit key hidden variables.
A single position reading cannot report velocity or contact friction.
Subtracting two consecutive noisy position readings magnifies sensor noise wildly.
In our deterministic tracking lab, raw position observations produced an RMSE of 0.4507.

## Why does running a physics simulator open-loop drift away from reality?

If raw readings are noisy, trusting a physics simulator alone looks tempting.
Yet running a simulator open-loop without fresh sensor feedback accumulates error on every tick.
Tiny errors in drag, mass, or friction compound steadily across steps.
In our lab test, an open-loop physics rollout drifted to an RMSE of 3.3985.
That is more than seven times worse than raw noisy sensing.

## Why does a Kalman belief filter beat both raw sensing and open-loop simulation?

A state-space belief filter maintains a running probability estimate over observed and hidden variables.
At each step, it predicts the next state forward using dynamics and motor commands.
When a new noisy reading arrives, it measures the surprise between prediction and measurement.

The Kalman gain weights prediction uncertainty against sensor noise to blend both cleanly.
Cross-covariance links observed position directly to hidden velocity.
In Lecture 4's worked 1D example, a cross-covariance of 1 yields gain K1 = [3/4, 1/4]^T.
A position-only measurement therefore updates hidden velocity automatically on every step.
In our lab test, closed-loop Kalman belief filtering cut position RMSE to 0.2208.
That beats both raw sensing (0.4507) and open-loop rollout (3.3985).

## Why do executable physics engines still suffer a sim-to-real gap?

Detailed engines such as Pymunk run 10 substeps of 10 ms inside a 10 Hz loop.
Even so, Lecture 3 names five structural sim-to-real gaps.
They are sensing noise, unknown parameters, rigid-vs-compliant mismatch, 50 to 100 ms loop lag, and sharp contact jumps.
Every real controller must therefore keep closed-loop feedback active.

## Why does exact Kalman belief filtering still break down?

Linear-Gaussian filters assume linear dynamics, additive Gaussian noise, and one unimodal bell curve.
They fail on raw camera pixels, nonlinear collisions, discontinuous contact jumps, or multimodal futures.

One direct experiment can disprove this explanation.
Run an open-loop physics rollout against a closed-loop Kalman filter under realistic process noise and drag mismatch.
If open-loop rollout matches or beats the filter on RMSE, closed-loop belief updating is unnecessary.
