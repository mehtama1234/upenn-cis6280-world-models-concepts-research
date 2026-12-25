---
title: "When Should an Agent Plan Live vs. Practice Policies Inside Its Imagination?"
topic: "latent-planning-vs-imagined-policy-learning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# When Should an Agent Plan Live vs. Practice Policies Inside Its Imagination?

Once an agent learns a world model, it faces a clear execution trade-off.
It can search hundreds of action sequences live before every move.
Or it can practice a fast policy inside imagined rollouts and act in one pass.

## Why does short-horizon live planning fall into greedy traps?

Every online planner must stop looking ahead after a finite horizon H.
Stopping at step H creates a boundary constraint that hides consequences past step H.
A move that grabs a small immediate reward can leave the agent stranded one step later.

Lecture 10 gives a concrete case with horizon H = 2 and discount gamma = 0.9.
Plan A gets rewards (5, 0) and ends with zero future value, scoring 5.0.
Plan B gets rewards (0, 0) but reaches a state worth 10 after step 2.
Without looking past step 2, a myopic planner scores Plan A at 5.0 and Plan B at 0.0.
It greedily picks the worse plan.

## Why does live trajectory search burn too much compute for fast control?

Sampling planners such as the Cross-Entropy Method (CEM) and MPPI test many trajectories every tick.
CEM samples N action sequences, runs M rollouts per sequence over horizon H, and refits across I rounds.
Total compute per tick scales as I x N x M x H rollout steps.

For example, LeWM runs N = 300 candidates, 30 elites, and H = 5 across 30 rounds.
In our deterministic lab, online CEM requires 45,000 rollout steps on every single control tick.
That heavy compute budget stalls fast onboard control loops.

## Why does Dreamer's imagined policy learning fix both myopia and speed?

Dreamer moves planning out of the live control loop and into offline imagination.
During training, it rolls out short latent paths and trains a value critic V_psi.
Attaching terminal value V_psi(x_H) to the end of each short rollout removes horizon myopia.
In Lecture 10's H = 2 case, bootstrapping adds 0.9^2 x 10 = 8.1 to Plan B.
That flips the choice cleanly from Plan A (5.0) to Plan B (8.1).

Dreamer then trains a fast actor network via pathwise gradients through imagined dynamics.
At execution time, the amortized actor needs 1 forward pass instead of 45,000 rollout steps.

## Why can both live planning and imagined policies exploit a flawed world model?

Optimizers search aggressively for high predicted scores.
In Ha and Schmidhuber's World Models (2018), an optimizer found adversarial dream states that failed in reality.
Both CEM and Dreamer trigger model exploitation unless regularization or uncertainty bounds imagined states.

## Why do agents still need live search when test-time goals change?

Amortized policies run in milliseconds on trained goals, yet cannot pivot instantly to new constraints.
When a brand-new obstacle or reward arrives at test time, online MPC or CEM adapts without retraining.

One direct experiment can disprove this explanation.
Truncate a Dreamer planner to H = 2 with zero terminal value on delayed-reward tasks.
If it matches bootstrapping with V_psi(x_H), finite-horizon boundary myopia is not limiting performance.
