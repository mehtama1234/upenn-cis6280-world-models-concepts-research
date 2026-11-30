# Deep Survey: Latent Planning (MPC/CEM/MPPI) vs. Imagined Policy Learning (Dreamer)

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-07-generative-models-i.txt` (52 slides)
> - `raw-material/extracted/lecture-09-planning-control-world-models.txt` (58 slides)
> - `raw-material/extracted/lecture-10-policy-value-world-models.txt` (72 slides)
> - `raw-material/resources/fetched/world-models-ha-amp-schmidhuber.txt`
> - `raw-material/resources/fetched/dreamerv3-hafner-et-al.txt`

## 1. Generative Latents, VAEs & Model Exploitation (Lecture 7)
Lecture 7 bridges state-space models ($T=0$) to Variational Autoencoders (VAEs), deriving amortized variational inference, the ELBO identity, the reparameterization trick, and the KL decomposition into mutual information plus marginal mismatch: $I_q(X;Z) + D_{\text{KL}}(q_\phi(z)\,\|\,p(z))$.
- Diagnoses **posterior collapse** (when an expressive decoder ignores $z$) and rate-distortion trade-offs, compares explicit VAEs against implicit GAN minimax/mode collapse, and reviews Ha & Schmidhuber's *World Models (2018)* (VAE + MDN-RNN + CMA-ES), highlighting **model exploitation** when an optimizer discovers adversarial dream states that score high in the simulator but fail in reality.

## 2. Online Planning with Learned World Models: MPC, CEM & MPPI (Lecture 9)
Lecture 9 contrasts exact quadratic LGSSM planning against nonlinear latent planning:
- **Receding-Horizon MPC:** Plans over horizon $H$ but executes only $K \le H$ actions before re-observing reality (e.g., LeWM uses $H=K=5$ macro-steps = 25 environment steps).
- **Sampling Planners (CEM & MPPI):** Cross-Entropy Method (CEM) samples $N$ candidate action sequences, evaluates rollouts across $M$ ensemble/stochastic samples, and refits the sampling distribution to top-$N_e$ elites across $I$ rounds (e.g., LeWM uses $N=300, N_e=30, H=5$ across 30 CEM rounds). MPPI uses exponential cost-weighted perturbations.
- **Compute Budget Wall:** Online planning pays $I \times N \times M \times H$ world-model rollouts at every decision tick, while projected action-gradient planning faces local minima and Jensen's inequality gaps under stochastic transitions.

## 3. Amortizing Planning into Imagined Policy & Value Learning (Lecture 10)
Lecture 10 introduces **Dreamer** to escape the $I \times N \times M \times H$ online search bottleneck and finite-horizon myopia:
- **Finite-Horizon Tail-Value Bootstrapping:** A concrete worked example ($H=2, \gamma=0.9$) compares Plan A with rewards `(5, 0)` and terminal value `0` (total `5.0`) against Plan B with rewards `(0, 0)` and terminal value `10` (total `0.9^2 \times 10 = 8.1`). Without a learned critic tail value $V_\psi(x_H)$, short-horizon planning greedily picks the wrong plan.
- **Pathwise Actor Gradients:** Dreamer rolls out imagined latent trajectories inside its RSSM, trains a value critic $V_\psi$ by bootstrapping, and differentiates actor returns directly through the differentiable imagined dynamics.

## 4. What Evidence Does Not Establish
Local lecture decks establish clear test-time speed advantages for amortized Dreamer policies over online CEM, while noting that amortized policies adapt less flexibly to brand-new test-time reward goals than online receding-horizon planners.
