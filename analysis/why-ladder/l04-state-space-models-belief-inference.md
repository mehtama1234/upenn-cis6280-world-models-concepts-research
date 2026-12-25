---
id: "course_concept:cis6280-l04-state-space-models-belief-inference"
title: "State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues"
source: "raw-material/extracted/lecture-04-state-space-models.txt"
sha256: "5cbd543f906800e104f4aaaea1d145b5d5ce2b1b0369c1f747736579685f8d3b"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues

One noisy sensor reading cannot reveal hidden motion. Knowing where a cart sits right now says nothing about its speed. State-space models solve this partial-information problem by combining motion rules with a sequence of noisy clues.

## Why Separate the Hidden World State from the Sensor Observation?

A State-Space Model, or SSM, separates hidden reality from noisy measurements. The hidden state `s_t` holds every physical detail needed to predict the next state given action `a_t`. That rule is the Markov property: older states add no extra information once `s_t` is known.

The observation `o_t` is the noisy clue our sensor reports, such as a jittery position reading or camera image. Three probability laws define the full model:

- Initial law `p(s_0)`: where the hidden state starts.
- Transition law `p(s_{t+1} | s_t, a_t)`: how physics and actions move the hidden state.
- Observation law `p(o_t | s_t)`: how the hidden state produces noisy clues.

Keeping `s_t` and `o_t` separate stops the agent from mistaking sensor noise for physical motion.

## Why Does One Sensor Reading Leave Hidden Motion Underdetermined?

This exposes a root information limit. Suppose a cart moves along a straight line with hidden position `p_t` and hidden speed `v_t`. Our sensor only reports noisy position `o_t = p_t + noise`.

One single position reading fits every possible speed. That is structural ambiguity, not just measurement noise. Even a noise-free position reading at one instant cannot reveal speed.

Two readings taken at consecutive steps break the tie. Comparing `o_1` with `o_0` shows how far the cart moved. In linear systems, the observability matrix `O_H` stacks sensor and motion matrices across `H` steps. When `O_H` has full column rank `n`, a noise-free window uniquely identifies the starting hidden state. For 1D position and speed, two steps give `rank(O_2) = 2`, making speed observable.

## Why Must a Filter Track Uncertainty Spread Alongside Its Best Guess?

Keeping only one point guess leaves the agent blind to trust levels. Should it trust its motion prediction or the fresh noisy reading? A Bayesian belief filter tracks a full probability distribution `p(s_t | h_t)` over the hidden state given past history.

In a Linear-Gaussian State-Space Model (LGSSM), that belief is a Gaussian with mean and covariance `P`. The Kalman filter updates this belief in two alternating steps:

- Predict: advance mean and covariance using linear motion, adding process noise `Q` as uncertainty grows.
- Correct: subtract the predicted observation from the new reading `o_t` to form the innovation residual `nu_t`.

The Kalman gain `K = P^- C^T S^-1` weights that surprise automatically. High sensor noise keeps `K` small so the filter trusts motion predictions more. High prediction uncertainty raises `K` so the filter trusts the new clue more.

## Why Can a Position-Only Sensor Update Hidden Velocity?

The link lives in the off-diagonal cross-covariance `P_vp^-` inside `P^-`. Cross-covariance measures how predicted position errors and predicted speed errors move together.

If true speed was higher than guessed, the cart also arrives further ahead than predicted. Seeing a positive position surprise therefore gives direct evidence that hidden speed is higher too. Because `P_vp^-` is nonzero, one position surprise updates both position and hidden speed at once.

Deterministic verification in `lab05_kalman_belief_filter` confirms this gain. Closed-loop Kalman filtering cuts position RMSE to `0.2208`. Raw sensor readings alone yield `0.4507`, and open-loop rollout without sensor updates drifts to `3.3985`.

## Why Can We Learn Unknown Dynamics Straight from Observed Clues?

An SSM supports three jobs: defining the model, inferring beliefs, and learning parameters. The Kalman forward pass outputs predicted observation mean and variance `S_t` at every step. That yields the exact sequence negative log-likelihood directly.

Each step balances two terms: normalized prediction error `nu_t^T S_t^-1 nu_t` and predictive spread `log |S_t|`. Optimizing this sum by direct gradients or EM stops the model from cheating by inflating spread endlessly. For discrete hidden states, a Hidden Markov Model (HMM) runs the exact same predict-correct loop using finite sums.

## Why Do Exact Kalman Filters Break Down on Real Camera Worlds?

Lecture 4 lists five boundaries where exact LGSSMs fail:

- Non-Markov state choices that omit key hidden variables.
- Nonlinear motion such as sudden rigid-body impacts.
- Nonlinear high-dimensional observations such as raw camera images.
- Multimodal futures where one Gaussian mean lands between two valid paths.
- Time-varying physical parameters such as changing surface grip.

Real visual worlds cross these boundaries, motivating learned neural encoders and nonlinear latent models.

## A Concrete Worked Example

Take the 1D moving object from Lecture 4 with a position-only sensor. Before reading `o_1`, the predicted speed mean is `2` and the cross-covariance is `P_vp^- = 1`.

The Kalman gain equals `K_1 = [3/4, 1/4]^T`. Now a position-only reading `o_1 = 5/2` arrives higher than predicted. Multiplying the position surprise by `1/4` raises the hidden speed mean from `2` to `9/4`, with no speedometer at all.

## What Would Prove This Explanation Wrong?

Take the 1D moving object with a noisy position-only sensor. Force cross-covariance `P_vp^-` to zero, or throw away past observations. If either crippled filter matches the full Kalman filter's velocity and position RMSE, cross-covariance belief inference fails.

If a hidden variable never affects any future sensor reading, observability fails and no sequence of clues can recover it.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-04-state-space-models.txt` (pages 3–55, complete read) and `data/exports/lab-verification-results.json` (`lab05_kalman_belief_filter`).
- Key sections: SSM laws and LGSSM equations (pages 3–12), observability rank test (pages 13–17), exact Kalman update and 1D numerical example (pages 18–39), and NLL learning, HMM filtering, and five boundaries (pages 40–55).
- Boundary: exact closed-form filtering holds strictly for linear-Gaussian systems and finite discrete HMMs.
