---
title: "When Should an Agent Plan Live vs. Practice Policies Inside Its Imagination?"
topic: "latent-planning-vs-imagined-policy-learning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# When Should an Agent Plan Live vs. Practice Policies Inside Its Imagination?

Learning an accurate latent world model solves only half of decision-making.
The agent still must turn predicted futures into actions under tight compute and horizon limits.
CIS 6280 Lectures 7, 9, and 10 contrast online latent planning against imagined policy learning.

## Why do generative latent models face posterior collapse and model exploitation?

Lecture 7 links state-space models to Variational Autoencoders (VAEs) via amortized inference and the ELBO.
The KL term splits into mutual information plus marginal mismatch: I_q(X; Z) + D_KL(q_phi(z) || p(z)).
When a strong decoder ignores latent code z, posterior collapse wipes out useful state compression.

Ha and Schmidhuber's World Models (2018) paired a VAE, an MDN-RNN, and CMA-ES control.
That system exposed model exploitation as a core planning hazard.
An aggressive optimizer discovers out-of-distribution dream states with fake high scores that fail in reality.

## Why does online receding-horizon planning scale badly with lookahead length?

Lecture 9 analyzes nonlinear receding-horizon Model Predictive Control (MPC) inside learned latent models.
At each tick, MPC plans over horizon H and executes K <= H steps before re-observing.
For example, LeWM uses H = K = 5 macro-steps, matching 25 environment steps.

Sampling planners such as the Cross-Entropy Method (CEM) and MPPI avoid local gradient traps.
CEM samples N action sequences, evaluates M stochastic rollouts, and refits to top Ne elites across I rounds.
MPPI weights perturbed action trajectories exponentially by cost.
However, live compute scales multiplicatively as I x N x M x H rollout steps per tick.
LeWM's budget of N = 300, Ne = 30, H = 5 across I = 30 rounds burns 45,000 steps per tick.

## Why do projected action-gradient planners struggle inside stochastic models?

Gradient descent over action sequences looks cheaper than sampling search.
Yet nonlinear latent dynamics create sharp local minima that trap gradient optimizers.
Under stochastic transitions, pushing expectations inside nonlinear costs also introduces Jensen's inequality bias.

## Why does truncating lookahead at step H cause greedy failures?

Every finite horizon H imposes a hard boundary constraint.
Any reward or failure occurring at step H + 1 stays invisible to truncated search.
Lecture 10 demonstrates this with H = 2 and discount gamma = 0.9.
Plan A collects rewards (5, 0) and ends with terminal value 0, scoring 5.0.
Plan B collects rewards (0, 0) but reaches a state worth 10 past step 2.
Without terminal value estimation, a 2-step planner scores Plan A at 5.0 and Plan B at 0.0.
It selects the myopic trap every time.

## Why does Dreamer combine terminal value bootstrapping with imagined actor gradients?

Dreamer V1 through V4 (Lecture 10) solves both online search latency and horizon myopia.
During training, it rolls out short imagined trajectories inside its RSSM.
A learned critic V_psi(x_H) estimates long-term value past step H and attaches it to the rollout tail.
In the H = 2 case, Plan B gains 0.9^2 x 10 = 8.1 and beats Plan A's 5.0.

Dreamer then updates an actor network via pathwise gradients through differentiable latent dynamics.
At test time, planning is amortized into 1 forward pass instead of 45,000 search steps.

## Why can amortized policies still lose to online planning at test time?

Amortized Dreamer actors run in milliseconds on objectives seen during training.
However, they cannot pivot instantly when a brand-new goal arrives at deployment.
A sudden safety constraint or altered reward function requires retraining an amortized actor.
Online MPC and CEM adapt to novel test-time rewards immediately without retraining.
Local lectures note that no single hybrid ratio of search versus policy fits every control domain.

## Why does increasing CEM candidate samples not fix horizon myopia?

Engineers sometimes try to fix myopic blunders by raising candidate samples N at the same horizon H.
Adding more samples at H = 2 only searches step-2 rewards more exhaustively.
It still cannot see a reward or failure occurring at step 3.
Escaping horizon myopia requires either longer horizons or a learned terminal critic V_psi(x_H).
Both online search and imagined policies also require regularization to stop model exploitation.

## What did the deterministic verification lab measure?

Lab 06 (`lab06_horizon_myopia_dreamer`) tested both the horizon flip and online compute savings.
At H = 2 without bootstrapping, Plan A scored 5.0 while Plan B scored 0.0.
Adding terminal value V_psi(x_H) kept Plan A at 5.0 and raised Plan B to 8.1.
On execution cost, online CEM required 45,000 rollout steps per tick.
Amortized Dreamer required just 1 step per tick.

## What controlled test would disprove this explanation?

One direct experiment can falsify this boundary-myopia diagnosis.
Truncate a Dreamer planner to H = 2 with zero terminal tail value on delayed-reward tasks.
If it achieves the exact same return as bootstrapping with V_psi(x_H), finite-horizon myopia is not limiting performance.
