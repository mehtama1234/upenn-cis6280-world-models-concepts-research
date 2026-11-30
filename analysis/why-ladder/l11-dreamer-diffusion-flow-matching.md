# From Dreamer Latent Rollouts to Diffusion and Flow Matching World Models

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l11-dreamer-diffusion-flow-matching`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt`
- **SHA-256:** `d4e564c9e5dfbaa6f51e1bf377c115f48d0919a14c0e387a5805530e49c10657`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Dreamer replaces repeated online action search with a reusable actor-critic trained inside short RSSM imaginations using a tail-value predictor V_psi(x_H) and reparameterized dynamics gradients; in parallel, generative modeling moves from one-shot VAEs to progressive noise-to-data chains (DDPM), deterministic skip-level sampling without retraining (DDIM), and continuous velocity-field regression along straight noise-to-data pairs (Flow Matching).
2. **Why it helps:** In Dreamer, adding a tail-value estimate covers rewards past the rollout cutoff H, and differentiating returns through reparameterized actions and transitions propagates exact local action-to-return sensitivity into a reusable policy instead of re-searching from scratch at every step; in DDIM and Flow Matching, removing fresh per-step noise and learning a continuous motion field lets a single initial noise draw follow a deterministic path with far fewer network evaluations.
3. **Why that matters (`waiting_or_movement` limit):** Repeatedly searching action sequences at every decision step or taking hundreds of tiny random reverse denoising steps burns sequential compute and wall-clock time before a usable action or clean observation appears; amortizing behavior into a policy and turning noisy random walks into directed deterministic motion directly reduces this sequential waiting and movement cost.
4. **Simple picture:** Instead of redrawing a full travel route from scratch at every street corner, a driver memorizes good turn habits and a map of remaining trip time; similarly, instead of shuffling randomly through a blizzard one inch at a time, a hiker follows a steady compass arrow straight toward camp.
5. **Disproof test:** If a short-horizon Dreamer actor without a tail-value predictor matched full-horizon returns, or if taking large deterministic DDIM or Flow Matching steps produced the same sample quality as small steps even on sharply curved conditional velocity fields, the claimed mechanisms would fail.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `sketch`, `static`, `guide`, `path`, `guess`
- **Question & purpose:** Why can we neither plan every move from scratch forever nor turn pure static into a sharp picture in one lucky leap?
- **Plain answer:** Thinking ahead step by step is slow, so a short mental sketch stops before the game ends. A value guess fills in what happens after that cutoff, and a learned habit lets you act right away without searching again. Building a rich picture faces a matching wall: turning pure static into a clear scene in one jump is too hard. Instead, you learn a steady guide that nudges static along a smooth path toward a clean image. Once the starting static is picked, following that guide without fresh random bumps lets you take fewer steps along the path.
- **Answer-changing condition:** If the mental model mispredicts future rewards, or if many different clean scenes pass through the same blurry middle point and bend the average path, short cuts and large steps will drift off target.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Consider an artist restoring a heavily speckled photograph while also learning to drive a familiar commute. At first the driver checks a map at every turn, which wastes time; after practice, a quick glance at the road triggers the right turn and a rough sense of remaining travel time. Likewise, the artist removes heavy static in stages, and once the clean-up direction is clear, takes larger confident brush strokes instead of tiny jittery dabs.
- **What the analogy does NOT preserve:** The analogy hides that in Flow Matching, straight training lines between random static and real photos still average into curved generation paths whenever multiple pairs cross the same middle point, and in Dreamer, gradients flow backward through the imagined model while holding the model weights frozen.
- **Unfamiliar transfer puzzle:** A warehouse robot planner currently runs 200 simulated delivery rollouts before every single turn, and its synthetic floor-map generator takes 1,000 tiny random-noise refinement steps to produce one plausible obstacle layout. How do you speed up both loops without losing long-term delivery quality or layout variety?
- **Same mechanism:** Both bottlenecks come from paying repeated sequential movement cost at decision or generation time; amortizing search into a value-backed policy removes per-turn search, and switching to deterministic skip-step updates or a velocity field shifts randomness to the initial draw so fewer sequential evaluations are needed.

### Transfer Rubric

- **Strong:** Identifies both amortizing per-turn search with a reusable policy plus a tail-value estimate for truncated rollouts, and replacing per-step random noise with a deterministic path or velocity field where initial noise alone supplies diversity.
- **Partial:** Suggests cutting the rollout horizon or taking fewer refinement steps directly, but misses the tail-value cutoff bias or assumes fresh noise at every step is required for diverse layouts.
- **Misconception:** Claims that predicting the clean layout in one step automatically removes the need for multi-step refinement, or that training on straight noise-to-data lines guarantees straight generation paths.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Value Model V_psi(x_H) and Return Target G_t** | The single-number guess of remaining future reward after a short imagined sketch ends, combined with predicted rewards inside the rollout to form a fixed regression target. |
| **Reparameterized Dynamics Gradient** | Holding the random draw fixed so the imagined return can be differentiated backward through the action and frozen world model to update only the policy weights. |
| **DDPM Reverse ELBO and Noise Prediction** | Training a shared denoiser to match the tractable clean-conditioned Gaussian reverse mean across corruption levels, simplified to predicting the added noise. |
| **Deterministic DDIM Sampling (eta = 0)** | Keeping the same single-level noisy distributions while removing fresh per-step noise so a chosen shorter subsequence of steps generates diverse outputs from the initial draw alone. |
| **Conditional Flow Matching (CFM)** | Regressing a continuous velocity field v_theta(r_tau, tau) onto straight noise-to-data displacements (y - z) so Euler integration moves static to data along a learned path. |

### Evidence Boundaries

- **Boundaries:** The lecture establishes the mathematical derivations and conceptual trade-offs of Dreamer, DDPM, DDIM, and Flow Matching from Hafner et al. (2020), Ho et al. (2020), Song et al. (2020), and Lipman et al. (2023); it explicitly notes that Dreamer prediction errors corrupt both critic and actor targets (p. 28) and defers connecting diffusion and flow matching directly into interactive video world models to later lectures (p. 61).
- **Verification script:** `none`
- **Source spans:**
  - Pages 7-15: Return R_t, rollout cutoff H, tail value V_psi(x_H), computed target G_0, and value regression loss L_V(psi) = E[1/2 (V_psi(x_t) - sg(G_t))^2].
  - Pages 17-24: Reusable actor-critic vs. per-decision CEM, score-function vs. dynamics gradient, fixed theta/psi with active action derivatives, and reparameterization for tanh Gaussian actions and RSSM prior transitions.
  - Pages 29-30: Dreamer Figure 4 horizon sensitivity with and without value prediction, and true episode termination vs. rollout cutoff H.
  - Pages 32-46: Hierarchical VAE view of DDPM, Gaussian forward marginal y_j = sqrt(alpha_bar_j) y_0 + sqrt(1 - alpha_bar_j) epsilon, tractable reverse posterior q(y_{j-1} | y_j, y_0), ELBO weighted mean MSE, and equivalent mu/epsilon/x_0/v parameterizations.
  - Pages 47-52: DDIM non-unique cross-level coupling, deterministic eta = 0 update reusing predicted clean and noise components, and shorter subsequence sampling without retraining.
  - Pages 53-60: Flow Matching velocity ODE dr_tau/dtau = v_theta(r_tau, tau), linear interpolation r_tau = (1 - tau)z + tau y, CFM objective E||v_theta(r_tau, tau) - (y - z)||^2, conditional expectation v*(r, tau) = E[y - z | r_tau = r], and curved trajectories from straight training pairs.
