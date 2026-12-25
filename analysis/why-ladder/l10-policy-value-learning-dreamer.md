---
id: "course_concept:cis6280-l10-policy-value-learning-dreamer"
title: "Policy and Value Learning in World Models: Dreamer and Actor-Critic Imagination"
source: "raw-material/extracted/lecture-10-policy-value-world-models.txt"
sha256: "ca6fe82192136135a902ec60ae59971d4ffb5e6048768a045e9b6cc53a56c270"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Policy and Value Learning in World Models: Dreamer and Actor-Critic Imagination

Online planners such as CEM search from scratch at every step. They also stop looking past a short horizon `H`. Rewards beyond step `H` stay invisible, causing short-sighted traps even inside an accurate simulator. Dreamer solves both horizon blindness and search cost by learning a value critic and a reusable actor policy inside imagined rollouts.

## Why Does Finite-Horizon Planning Pick Short-Sighted Traps?

Every finite-horizon rollout hits a hard boundary constraint at step `H`. Any reward arriving after step `H` adds zero to a pure `H`-step sum.

Lecture 10 proves this with horizon `H = 2` and discount `gamma = 0.9`:

- Plan A earns `(5, 0)` inside the 2-step window and `0` afterward. Its total return is `5.0`.
- Plan B earns `(0, 0)` inside the 2-step window and `10` right after step `2`. Its discounted return is `0.9^2 * 10 = 8.1`.

Any pure `H = 2` planner sees `5.0` versus `0.0` and picks the worse Plan A. Deterministic verification in `lab06_horizon_myopia_dreamer` reproduces this exact flip. Without terminal value bootstrapping, `H = 2` planning picks Plan A (`5.0` vs. `0.0`). Adding terminal value `V_psi(x_H)` flips the decision to Plan B (`8.1` vs. `5.0`).

## Why Does Adding a Learned Value Critic Fix the Horizon Boundary?

A value function `V_psi(x_t)` estimates total remaining discounted reward from latent state `x_t`. Instead of cutting off the score at step `H`, we bootstrap the tail with the critic:

`G_hat_H(U) = sum_{k=0}^{H-1} gamma^k r_hat_{t+k+1} + gamma^H V_psi(x_hat_{t+H})`

In our example, the critic scores Plan A's end state at `0` and Plan B's end state at `10`. Discounting by `0.81` restores Plan B's full value of `8.1`.

The critic trains inside imagined rollouts using bootstrapped one-step targets:

`y_t = r_hat_{t+1} + gamma (1 - d_{t+1}) sg[V_psi(x_hat_{t+1})]`

Stopping gradients `sg[...]` through the target keeps critic learning stable.

## Why Does Reward Supervision Shape the RSSM Latent State Differently Than LeWM?

PlaNet and Dreamer add a learned reward predictor trained by squared error on recorded rewards. For example, Reacher uses a sparse reward `r = 1[d <= 0.06]`. Gradients from observation NLL, reward NLL, and `KL(q || p)` all flow into the shared RSSM state `(h_t, s_t)`.

LeWorldModel (LeWM, 2026) takes a different path with no reward labels and no pixel decoder. It trains a causal AdaLN predictor on aligned targets using `L = L_pred + 0.1 * L_SIGReg`. It then plans toward an encoded goal image using squared L2 distance. In LeWM's PushT Table 7 ablation, adding pixel reconstruction loss did not improve planning.

## Why Train a Reusable Actor Policy Instead of Running CEM Every Step?

Online CEM pays heavy compute at every decision. On PushT, LeWM runs `N = 300` plans and keeps `N_e = 30` elites. It rolls out `H = 5` steps for up to `30` rounds. In `lab06_horizon_myopia_dreamer`, online CEM costs `45,000` rollout steps per control tick.

CEM also struggles when two good paths split around an obstacle. Averaging elites can land the Gaussian mean straight inside the obstacle. Dreamer avoids repeated online search by training a reusable actor policy inside imagined RSSM rollouts. At test time, picking an action takes just `1` step instead of `45,000`.

## Why Does Dreamer Differentiate Through Imagined Dynamics Instead of Only Using Policy Gradients?

Standard policy gradients raise the log-probability of higher-advantage moves. That black-box update suffers high variance.

Dreamer already has a differentiable latent transition model. It sends pathwise gradients straight through reparameterized actions, latent transitions, predicted rewards, and terminal values. World-model and critic weights stay fixed during this actor update. This gives cleaner analytic learning signals for continuous control.

## Why Can Online Planning Still Beat a Learned Policy When Goals Change?

A learned actor distills one fixed reward function into fast habits. If a user swaps in a brand-new goal photo at test time, a fixed actor must retrain. Goal-conditioned CEM in LeWM or V-JEPA 2-AC replans toward the new goal right away.

Dreamer's actor and critic also rely on model accuracy. If the RSSM reward head or latent dynamics carry bias, pathwise gradients can steer the actor into model errors that fail in reality.

## A Concrete Worked Example

Picture a grid battery deciding whether to sell power now or wait for an evening surge 3 hours away. Its simulator uses horizon `H = 2` hours and discount `gamma = 0.9`.

Selling now earns `(5, 0)` and leaves the battery empty, totaling `5.0`. Waiting earns `(0, 0)` inside the window and `10` at hour 3, totaling `8.1`. Pure 2-hour CEM drains the battery every afternoon because hour 3 sits past `H = 2`. Adding terminal value `V_psi(x_2)` values stored charge at `10` and flips the move to waiting. Training a Dreamer actor in imagination also removes heavy per-tick search.

## What Would Prove This Explanation Wrong?

Compare pure `H = 2` CEM against value-bootstrapped planning and Dreamer on a delayed-payoff task. Set zero reward for `H` steps before a large tail payoff. If adding more CEM plans `N` or rounds inside `H = 2` discovers the tail payoff, the horizon-boundary claim fails.

If Dreamer's critic fails to rank the delayed-payoff state higher, or if differentiating through RSSM dynamics lowers real score due to model bias, the value boundary or dynamics gradients are miscalibrated.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-10-policy-value-world-models.txt` (pages 3–72, complete read).
- Lab verification: `data/exports/lab-verification-results.json` (`lab06_horizon_myopia_dreamer`).
- Key sections: agent interfaces (pages 3–5), LeWM Table 7 (pages 21–34), PlaNet reward supervision (pages 35–43), CEM elites and budget (pages 44–65), and Dreamer `H = 2` bootstrapping and pathwise actor updates (pages 66–72).
- Boundary: this lecture covers one-step critic targets and defers multi-step lambda-returns to later sessions; LeWM's PushT pixel-loss ablation is specific to that experiment.
