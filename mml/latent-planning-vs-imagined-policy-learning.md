---
id: domain_synthesis:latent-planning-vs-imagined-policy-learning
title: "Why Short-Horizon Planning Needs Tail Values and Policy Learning"
source: "research/deep-surveys/latent-planning-vs-imagined-policy-learning.md"
source_sha256: "f69c4fe2ef28e59da9f4dd27c3bbb6d59ace891ad895f1915d341cd7af31ef4e"
inspection_scope: "complete_source_read"
fundamental_limit: "boundary_constraint"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Short-Horizon Planning Needs Tail Values and Policy Learning

A controller with a learned world model can search action sequences live or practice a policy offline. Live search burns heavy compute at every tick. It also falls into greedy traps when its lookahead stops too early.

This brief draws on CIS 6280 Lectures 7, 9, and 10. It explains how terminal value bootstrapping and amortized policy learning resolve both limits.

## Why does finite-horizon online search fall into greedy traps?

Online planners such as CEM and MPPI sample candidate action sequences and roll them forward for `H` steps. They then refit sampling distributions around top elite sequences.

Because rollouts stop at step `H`, the planner cannot see consequences past step `H`. This creates a hard `boundary_constraint` limit.

A short-term reward inside horizon `H` can mask a severe penalty arriving at step `H + 1`. Increasing candidate samples `N` at the same horizon `H` never removes this myopia.

## Why does online trajectory search hit a wall-clock compute ceiling?

Live trajectory search scales multiplicatively across four factors. Each decision tick requires `I x N x M x H` rollout steps across iterations `I`, samples `N`, ensembles `M`, and horizon `H`.

Expanding `H` to avoid greedy traps raises test-time latency linearly. Longer rollouts also compound latent prediction error.

On embedded robot hardware, running tens of thousands of rollouts per tick misses real-time control deadlines.

## Why do tail-value bootstrapping and Dreamer solve myopia and latency?

Dreamer replaces live search with two coupled mechanisms trained inside differentiable latent rollouts (VAE/RSSM):

- **Terminal tail-value bootstrapping:** A critic `V_psi(x_H)` estimates long-term return past step `H`. Every short rollout prices future consequences past its boundary.
- **Amortized actor learning:** Pathwise gradients train a fast policy offline. Live execution needs one forward pass instead of online search.

In Lecture 10 (`H = 2`, `gamma = 0.9`), attaching `V_psi(x_H)` lifts Plan B from `0.0` to `8.1`. That beats myopic Plan A (`5.0`).

## Why does the verification lab quantify both the decision flip and speedup?

In `lab06_horizon_myopia_dreamer` (`data/exports/lab-verification-results.json`), a 2-step planner compares a myopic shortcut (Plan A) against a delayed-payoff route (Plan B):

- **Myopic `H = 2` planner:** scores Plan A at `5.0` vs. Plan B at `0.0` and picks the trap.
- **Bootstrapped `H = 2` planner with `V_psi(x_H)`:** scores Plan B at `8.1` vs. Plan A at `5.0` and flips the choice.
- **Test-time compute:** online CEM runs `45,000` rollout steps per tick vs. `1` step per tick for Dreamer.

## Why do amortized policies still lose to live search on novel goals?

An amortized actor compiles one training objective into fast reflexes. When a brand-new goal or sudden obstacle arrives at test time, the fixed policy cannot adapt without retraining.

Online MPC and CEM adapt immediately by optimizing the new cost live. Both approaches still suffer from model exploitation when simulators hallucinate fake rewards.

Weak latent bottlenecks can also trigger posterior collapse, erasing task-critical state variables.

## Why does this transfer to drone delivery and how can it be disproved?

Consider a battery-delivery drone running 2-step CEM on an onboard CPU. It grabs a tailwind shortcut saving 5 energy units now while stranding itself at step 3.

Adding a terminal value critic prices remaining battery reserve past step 2. Amortizing search into a Dreamer actor also removes live CPU lag.

This claim would be disproved if `H = 2` Dreamer with zero terminal value matched bootstrapped `V_psi(x_H)` return on delayed-reward tasks.

Lectures 7, 9, and 10 (Ha & Schmidhuber 2018, LeWM, Dreamer V1–V4) do not fix one optimal hybrid ratio across all domains.
