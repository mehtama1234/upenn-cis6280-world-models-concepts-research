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
