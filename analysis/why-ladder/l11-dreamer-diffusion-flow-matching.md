---
title: "From Dreamer Latent Rollouts to Diffusion and Flow Matching World Models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt"
sha256: "d4e564c9e5dfbaa6f51e1bf377c115f48d0919a14c0e387a5805530e49c10657"
inspection_scope: "complete_source_read"
---

# From Dreamer Latent Rollouts to Diffusion and Flow Matching World Models

Planning every move from scratch takes too long. Turning pure static into a sharp scene in one leap also fails. Both problems hit the same wall of sequential waiting and movement cost.

## Why Does Searching From Scratch at Every Step Break Down?

An online planner tests many action chains inside a learned world model. Before each move, it scores hundreds of imagined futures. It then runs the first step and throws the rest away.

That search repeats heavy work at every single tick. A real robot cannot pause for long searches between moves. In `lab06_horizon_myopia_dreamer`, online CEM search burns 45,000 rollout steps per tick.

Dreamer removes that repeated wait. It trains a reusable policy network inside its world model. At run time, the policy picks an action in 1 forward pass.

## Why Do Short Imagined Rollouts Mislead a Learner Without a Value Guess?

Long imagined rollouts let tiny model errors pile up fast. So Dreamer stops each imagined rollout at a short cutoff $H$. Stopping early hides every reward that arrives after step $H$.

To fix this blind spot, Dreamer trains a tail-value predictor $V_\psi(x_H)$. This predictor outputs one number estimating all rewards past the cutoff. Training blends the short rollout rewards with $V_\psi(x_H)$ into a return target $G_t$.

In `lab06_horizon_myopia_dreamer`, horizon $H = 2$ without $V_\psi(x_H)$ picks Plan A (score 5.0) over Plan B (score 0.0). Adding the tail value flips the choice to Plan B (score 8.1 vs 5.0). One simple guess lets a short sketch respect long payoffs.

True episode termination still differs from the artificial rollout cutoff $H$ (pp. 29–30). When a real episode ends early, future reward truly drops to zero. When a rollout only hits cutoff $H$, $V_\psi(x_H)$ carries the remaining value forward.

## Why Does Passing Gradients Through the World Model Beat Random Guessing?

A policy must learn which action tweaks raise future reward. Score-function methods try random tweaks and check which runs scored high. That trial-and-error signal gets noisy when actions have many dimensions.

Dreamer uses a direct path called a reparameterized dynamics gradient. It holds the random noise draw fixed during an imagined rollout. It also freezes the world model and value weights.

Math derivatives then flow backward through the imagined states into the policy. Each rollout shows how a tiny action shift changes future reward. That direct signal trains the policy far faster than blind trials.

## Why Can't a Generator Turn Pure Static Into a Sharp Scene in One Jump?

Generating a sharp picture from random static is a hard one-step map. Many different clean photos sit equally close to the same blurry middle. Asking one network to jump straight to a clean scene causes averaging blur.

Diffusion models (DDPM, Ho et al. 2020) split that leap into small steps. Forward corruption slowly adds Gaussian static $\epsilon$ to a clean image $y_0$. The reverse network learns one modest job: predict the added static at each level.

Small reverse steps keep each local update close to a simple bell curve. Every pass removes a tiny layer of static. Repeating that simple cleanup turns pure noise into sharp detail.

## Why Do Deterministic Paths and Velocity Fields Need Far Fewer Steps?

Standard DDPM adds fresh random static at every reverse step. That extra jitter forces hundreds of tiny cleanup passes. Each pass costs one full network call, so generation stays slow.

DDIM (Song et al. 2020) keeps the trained weights but sets fresh noise to zero ($\eta = 0$). All sample variety now comes from the single starting noise draw. Because the reverse path is deterministic, the sampler skips levels without retraining.

Flow Matching (Lipman et al. 2023) moves this idea to continuous time. Training draws straight pairs $r_\tau = (1 - \tau)z + \tau y$ from static $z$ to data $y$. A network learns a velocity field $v_\theta(r_\tau, \tau)$ pointing along $(y - z)$. Following that steady guide moves static to data in far fewer steps.

## Why Do Straight Training Lines Still Produce Curved Paths?

Straight training pairs do not guarantee straight generation paths. Many different static-to-photo pairs cross the exact same blurry middle state $r_\tau$.

At that crossing, the best velocity is the average $v^*(r, \tau) = \mathbb{E}[y - z \mid r_\tau = r]$. As noise clears, fewer clean photos remain reachable, so the average direction bends. That bend caps step size. In `lab02_video_self_forcing`, 50 Euler steps reach 0.02 error, while 2 large steps jump to 0.5183.

## Why Do Both Loops Fail If the Learned Model Drifts?

Neither shortcut works when the underlying model is badly wrong. In Dreamer, prediction errors corrupt both the value target and the actor gradient (p. 28). If the world model invents fake rewards, the policy learns useless habits.

In Flow Matching, sharply curved crossings force smaller steps or extra distillation. When many clean scenes share one blurry midpoint, large deterministic jumps drift off the manifold. Knowing when a shortcut breaks matters as much as the shortcut itself.

## A Concrete Worked Example

Picture a warehouse robot picking delivery turns while a map tool draws aisle layouts. Running 200 simulated rollouts before every turn stalls the robot at every corner. Training a value-backed policy inside short imaginations lets it turn in 1 pass.

Meanwhile, drawing a floor map with 1,000 noisy steps stalls every test batch. Switching to deterministic DDIM skips or a Flow Matching field cuts per-step jitter. The starting static draw still gives layout variety with far fewer passes.

Notice the shared limit in both loops. Each loop pays a sequential movement cost before producing one useful output. Amortized policies and deterministic velocity fields cut that wait without erasing long-term quality or variety.

## Plain-Word Glossary

- **Value Model $V_\psi(x_H)$:** A single-number guess of remaining reward after a short rollout stops.
- **Reparameterized Dynamics Gradient:** Holding random draws fixed so reward derivatives flow through frozen dynamics.
- **DDPM:** Progressive reverse cleanup trained to predict added Gaussian static at each noise level.
- **Deterministic DDIM ($\eta = 0$):** Reusing trained weights with zero fresh per-step noise to skip steps.
- **Conditional Flow Matching:** Learning a continuous velocity field along straight noise-to-data pairs $(y - z)$.

## What Would Prove This Explanation Wrong?

First, train a short-horizon Dreamer actor without a tail-value predictor $V_\psi(x_H)$. If it matches full-horizon returns on delayed-reward tasks, the cutoff claim fails.

Second, take large deterministic DDIM or Flow Matching steps on sharply curved velocity fields. If large steps match small-step quality without extra training, path curvature is not the speed wall.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt` (Hafner et al. 2020; Ho et al. 2020; Song et al. 2020; Lipman et al. 2023).
- **Spans:** Pages 7–15 (tail value, targets $G_t$); pages 17–24 (actor-critic, dynamics gradients); pages 29–30 (horizon sensitivity); pages 32–46 (DDPM); pages 47–52 (DDIM); pages 53–60 (Flow Matching).
- **Labs:** `lab06_horizon_myopia_dreamer` and `lab02_video_self_forcing` in `data/exports/lab-verification-results.json`.
- **Boundaries:** Model errors corrupt both critic and actor targets (p. 28). Interactive video world models are deferred to later lectures (p. 61).
