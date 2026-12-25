---
title: "How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators"
topic: "foundations-simulators-and-belief-inference"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators

Digital software agents work in reversible worlds with unit tests and clean rollbacks.
Physical robots face partial camera views, irreversible contact, and real-time loop delay.
CIS 6280 Lectures 1 through 4 explain why agents need internal simulators and belief inference.

## Why does purely reactive control fail on physical contact tasks?

Lecture 1 contrasts reversible code edits against the cup-and-tower failure: reach, contact, collapse, feedback.
Purely reactive control (Rodney Brooks) maps each current reading directly to an action.
Once a robot hand strikes an unstable tower, feedback arrives only after collapse.
Preventing irreversible failure requires an internal world model covering Representation, Prediction, and Interaction.

## Why do five historical lineages converge on one probabilistic formulation?

Lecture 2 traces Craik (1943), Tolman (1948), Wiener (1948), Bellman (1957), Kalman (1960), and Conant and Ashby (1970).
It links them to Shakey/STRIPS, System ID, MPC, Dyna, Schmidhuber (1990), SLAM, PILCO, World Models (2018), PlaNet/Dreamer, MuZero, JEPA, Genie 3, and Marble.
All of these systems solve one shared probabilistic problem.
An encoder compresses history h_t = (o_{<=t}, a_{<t}) into a state z_t = E_theta(h_t).
A predictor then forecasts conditional futures p_theta(Y_{t+1:t+H} | z_t, a_{t:t+H-1}).

## Why do executable physics engines still produce a sim-to-real gap?

Lecture 3 dissects one PushT `env.step(action)` inside Gymnasium and Pymunk.
A 10 Hz control loop sets target p* = p_t + 100 a_t.
Each step divides into K = 10 physics substeps of dt = 10 ms.
PD feedback drives motion via a_cmd = k_p(p* - p) - k_d v.
The solver runs semi-implicit Euler integration, broad and narrow contact checks, off-center impulses, Coulomb friction |j_t| <= mu j_n, and 10 contact iterations.

Even with this detail, five structural gaps separate simulation from real hardware.
Sensing noise corrupts every real measurement.
Physical parameters such as mass and friction remain hard to identify from outside views.
Rigid-body math misses compliant, deformable real surfaces.
Hardware pipelines add 50 to 100 ms of closed-loop delay.
Contact modes also jump discontinuously between sticking, sliding, and free motion.

## Why can sequences of partial readings recover hidden physical state?

A single position measurement hides velocity, creating an information limit.
Lecture 4 proves noise-free observability using the observability matrix O_H.
When rank(O_H) equals the state dimension n, stacked partial readings recover all hidden variables.
In a noise-free linear system, two position readings suffice to recover hidden velocity.

## Why does differentiating noisy readings fail while Kalman filtering succeeds?

On real hardware, subtracting two noisy position readings amplifies sensor noise sharply.
The Linear-Gaussian State-Space Model (LGSSM) Kalman filter avoids this via predict-correct recursion.
First, it projects state mean and uncertainty covariance forward using known dynamics.
Second, it computes the innovation between the predicted observation and the noisy measurement.
Third, it updates observed and hidden states with the uncertainty-weighted Kalman gain.

In Lecture 4's worked 1D example, prior cross-covariance P_{vp}^- = 1 yields gain K1 = [3/4, 1/4]^T.
That non-zero second entry updates hidden velocity directly from a position-only reading.

## Why does open-loop simulation drift faster than closed-loop belief filtering?

Without fresh sensor updates, process noise and parameter mismatch accumulate on every step.
Each step begins from a slightly wrong state and adds more error.
Even known motor commands cannot stop drift when true friction or load shifts.
Closed-loop filtering continuously pulls the drifting estimate back toward measured reality.

## What did the deterministic verification lab measure?

Lab 05 (`lab05_kalman_belief_filter`) tested position tracking under noisy sensing and imperfect dynamics.
Raw noisy observations alone produced an RMSE of 0.4507.
Open-loop physics rollout without sensor corrections drifted to an RMSE of 3.3985.
Closed-loop Kalman belief filtering blended both sources and cut RMSE to 0.2208.

## Why do exact LGSSM filters break on images, and what disproves this model?

Lecture 4 distinguishes a true Markov state s_t from a learned contextualized representation z_t.
Exact LGSSM filtering hits five explicit mathematical boundaries.
First, real observations often violate exact Markov sufficiency.
Second, contact and collisions create sharply nonlinear dynamics.
Third, raw camera images are high-dimensional nonlinear observations.
Fourth, a single unimodal Gaussian collapses across multimodal slip or bounce branches.
Fifth, time-varying physical drift shifts parameters during long runs.

Raw camera video therefore requires neural encoders and approximate variational or latent inference.
Closed-form Kalman updates alone cannot process high-dimensional pixels directly.

One direct experiment can disprove this explanation.
Compare an open-loop physics rollout against a closed-loop Kalman filter under process noise and drag mismatch.
If open-loop rollout matches or beats the filter on position and velocity RMSE, belief updating is unnecessary.
