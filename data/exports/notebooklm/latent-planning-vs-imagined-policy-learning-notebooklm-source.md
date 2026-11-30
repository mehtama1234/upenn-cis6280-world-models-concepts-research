# upenn-cis6280-world-models-concepts-research — When Should an Agent Plan Live vs. Practice Policies Inside Its Imagination?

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

---

# When Should an Agent Plan Live vs. Practice Policies Inside Its Imagination?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** search, horizon, trap, practice, habit

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can looking only two steps ahead pick the wrong move, and when should a robot practice a reflex in its head instead of searching live?

Live search tests hundreds of move sequences at every tick, which burns heavy compute and still falls into a greedy trap if its lookahead horizon stops too soon. Practicing a fast habit inside imagined rollouts—and adding a long-term score at the end of every short dream—lets the agent act instantly while avoiding short-sighted traps. This trade-off flips when a brand-new goal arrives at test time, where live search adapts immediately without retraining.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Instead of running expensive online CEM/MPPI trajectory search (I x N x M x H rollouts per tick) with myopic finite horizons, Dreamer amortizes planning by training actor and value-critic networks inside differentiable imagined latent rollouts with terminal tail-value bootstrapping V_psi(x_H).
2. **Why it helps:** Adding a learned tail value at the end of a short imagined horizon prevents greedy traps (in Lecture 10's H=2, gamma=0.9 example, Plan B's tail value 8.1 beats Plan A's myopic 5.0), while amortizing search into a fast actor network eliminates online rollout search cost at execution time.
3. **Why that matters:** Finite-horizon planning hits a sharp boundary_constraint: truncating lookahead at step H blinds the planner to consequences past H, while expanding H online multiplies search cost across candidate sequences and ensemble rollouts.
4. **Simple picture:** Picture a chess player deciding between grabbing a free pawn that gets their queen trapped three moves later versus setting up a quiet winning position: adding an endgame score at the horizon stops greedy blunders, and practicing tactics ahead of time lets them play fast blitz games.
5. **What would disprove it:** If truncating a Dreamer planner to H=2 with zero terminal tail value achieves the exact same return on delayed-reward tasks as bootstrapping with V_psi(x_H), then finite-horizon boundary myopia is not limiting performance.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Memorizing a daily commute route through practice so you drive effortlessly on autopilot, versus pulling over to re-run GPS route search whenever a new bridge closes.
- **Where the analogy breaks:** A GPS search evaluates an exact road graph, whereas latent world-model planning and Dreamer imagination can both suffer from model exploitation if the learned simulator hallucinates high-reward dream states.
- **Boundary / counterexample:** Amortized policies act in milliseconds on known goals but cannot pivot instantly to novel test-time constraints the way online MPC/CEM can; both fail if the optimizer exploits hallucinations in an imperfect world model.
- **Transfer puzzle:** A drone battery-delivery controller plans 2 steps ahead using live CEM search. It repeatedly grabs a fast tailwind shortcut that saves 5 units of energy now but leaves the drone stranded with zero reserve 3 steps later, while also lagging on its onboard CPU. *Why does the 2-step planner pick the doomed shortcut, and how does adding a terminal value critic plus imagined policy training solve both failures?*
  - *Strong answer:* Identifies finite-horizon myopia (boundary_constraint past H=2) and heavy online I x N x M x H compute cost; recommends attaching a learned terminal value V_psi(x_H) to value remaining battery reserve past step 2 and amortizing search into a fast imagined-rollout actor (Dreamer).
  - *Common misconception:* Claims increasing CEM candidate samples N at the same H=2 horizon will make the drone see the step-3 battery trap.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Cross-Entropy Method (CEM) & MPPI** (Iterative live search that samples action sequences and refits around top elites), **Finite-Horizon Tail-Value Bootstrapping (Dreamer)** (Attaching a long-term score to the end of a short dream so the planner avoids greedy traps), **Model Exploitation & Posterior Collapse** (Finding fake high-scoring loopholes in a flawed simulator or ignoring latent state)
- **Source:** `research/deep-surveys/latent-planning-vs-imagined-policy-learning.md` (SHA-256: `f69c4fe2ef28e59d…`)
- **What proof does not establish:** Grounded in CIS 6280 Lectures 7, 9, and 10 (including Ha & Schmidhuber 2018, LeWM CEM budgets, and Dreamer V1–V4); does not establish a single optimal hybrid ratio of online search vs. amortized policy across all control domains.
