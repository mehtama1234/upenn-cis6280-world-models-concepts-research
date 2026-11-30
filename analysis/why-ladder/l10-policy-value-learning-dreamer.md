# Policy and Value Learning in World Models: Dreamer and Actor-Critic Imagination

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l10-policy-value-learning-dreamer`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-10-policy-value-world-models.txt`
- **SHA-256:** `ca6fe82192136135a902ec60ae59971d4ffb5e6048768a045e9b6cc53a56c270`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of re-running a finite-horizon action search from scratch at every decision (like CEM in LeWorldModel with goal distance or PlaNet with RSSM predicted rewards), Dreamer learns a reusable policy (actor pi_phi) and a value function (critic V_psi) directly inside imagined RSSM rollouts—bootstrapping a terminal value V_psi(x_hat_{t+H}) to capture return beyond the finite imagination horizon H and updating the actor by differentiating imagined returns through reparameterized actions and learned dynamics.
2. **Why it helps:** Adding a learned terminal value function estimates long-term return past the H-step imagination cutoff so the agent does not pick short-sighted traps, while training a shared actor network turns repeated imagined rollouts into an instant state-to-action mapping instead of paying N-plan CEM search at every real step.
3. **Why that matters (`boundary_constraint` limit):** Every finite-horizon rollout hits a hard horizon boundary at step H: in Lecture 10's worked example (H = 2, gamma = 0.9), Plan A scores (5, 0) with tail 0 for total 5, while Plan B scores (0, 0) with tail 10 for total 8.1—so any pure H-step planner blind to the boundary picks the worse Plan A, and online search must still spend heavy compute at every decision (e.g. LeWM's N = 300 plans x 30 rounds).
4. **Simple picture:** Playing chess with a two-move lookahead: if you only count pieces captured in the next two moves, you grab a pawn and walk into checkmate on move three; learning a board-strength score (value) tells you how good the position is after two moves, and practicing hundreds of imagined games builds fast instincts (policy) so you do not have to search every move from scratch.
5. **Disproof test:** Compare a pure finite-horizon CEM planner (H = 2, no terminal value) against a value-bootstrapped planner or Dreamer actor-critic on a delayed-payoff task where the best move yields zero immediate reward for H steps before a large tail payoff: if the critic fails to rank the delayed-payoff state higher than the myopic trap, or if an actor differentiated through RSSM dynamics loses performance when transferred back to the real environment due to model bias, then the value boundary or imagined-dynamics gradients are miscalibrated.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `horizon`, `tail`, `habit`, `score`, `search`
- **Question & purpose:** Why can looking only a few steps ahead pick the wrong move even with a good simulator, and how do a learned value score and reusable policy fix that?
- **Plain answer:** An online planner runs a fresh search over candidate moves at every step, yet it can only look ahead to a short horizon. Any payoff past that cutoff stays invisible. As a result, the search grabs a small early prize and misses a much larger tail reward later. Learning a value score fixes that blind spot by estimating the total reward left after the horizon ends. Learning a reusable policy turns those imagined trials into a fast habit. The agent can then pick moves right away without searching from scratch each time.
- **Answer-changing condition:** A fixed policy habit can fail if the value score is trained on inaccurate imagined futures. It can also fall behind fresh online search when the task goal changes completely at test time, such as swapping to a new goal photo.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Saving for a house while budgeting only two weeks ahead: if your budget stops at Friday's paycheck, skipping a workshop to grab a quick overtime shift looks richer, until a long-term career value estimate shows that the workshop pays off far more after the two-week cutoff.
- **What the analogy does NOT preserve:** A human budgeter uses a fixed calendar and known wages, whereas Dreamer trains its value critic via bootstrapping on its own imagined RSSM rollouts (holding model weights fixed while backpropagating actor gradients through reparameterized actions and transitions), so errors in the learned reward head or latent dynamics can bias both the critic and the actor.
- **Unfamiliar transfer puzzle:** A battery-grid controller uses an accurate 2-hour simulator and runs a fresh action search every 5 minutes to maximize revenue over the next 2 hours. Every afternoon it drains the battery early for moderate prices and arrives empty right before the evening price surge 3 hours away. How do adding a terminal value function and a learned policy address both its myopic bidding and its heavy 5-minute search cost?
- **Same mechanism:** The 2-hour cutoff creates the exact same horizon boundary as Lecture 10's Plan A (5, 0, tail 0 -> 5) vs. Plan B (0, 0, tail 10 -> 8.1): a terminal value function V(state_at_2h) prices the stored charge left at the boundary so the controller saves power for the evening surge, while distilling imagined rollouts into a policy removes the need to run heavy multi-round search every 5 minutes.

### Transfer Rubric

- **Strong:** Identifies the 2-hour horizon boundary as the cause of myopic draining, explains how a learned terminal value function estimates post-horizon revenue (preserving charge for the surge), and explains how training a reusable policy in imagination replaces expensive per-step search with fast action selection.
- **Partial:** Suggests extending the simulator horizon or adding a value estimate, but does not explain how value bootstrapping bridges the finite cutoff or how a learned policy differs from per-decision CEM search.
- **Misconception:** Assumes increasing the number of CEM search rounds or candidate plans within the same 2-hour window will discover the 3-hour evening surge.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Value Function & Horizon Bootstrapping (V_psi, G_hat_H)** | Estimating expected remaining discounted return from state x_t = (h_t, s_t) so a finite H-step imagined return G_hat_H(U) = sum_{k=0}^{H-1} gamma^k r_hat_{t+k+1} + gamma^H V_psi(x_hat_{t+H}) accounts for payoffs beyond the horizon boundary. |
| **Dreamer Actor-Critic in Imagination** | Using a learned RSSM to roll out imagined trajectories, training a critic V_psi on bootstrapped imagined returns (with stop-gradient targets), and updating a reparameterized actor a_t = g_phi(x_t, eps_t) by differentiating G_hat_H directly through actions, latent states, rewards, and values with model and critic weights held fixed. |
| **RSSM Reward Supervision (PlaNet / Dreamer)** | Adding a learned reward predictor r_hat_t = rho(h_t, s_t) trained by squared error against recorded env.step rewards—shaping the shared latent state (h_t, s_t) alongside observation NLL and prior/posterior KL so imagined plans can be scored without real env.step calls. |
| **LeWM Goal-Cost CEM vs. PlaNet Reward CEM vs. Dreamer Policy** | LeWM trains jointly with prediction MSE + SIGReg (no target detach, no reward labels) and plans with CEM (N=300, N_e=30, H=5, up to 30 rounds) to minimize ||z_hat_{t+H} - z_goal||^2; PlaNet plans with CEM to maximize predicted RSSM reward sum; Dreamer amortizes behavior into reusable actor and critic networks. |
| **Policy Gradient vs. Differentiating Through Imagined Dynamics** | Standard policy gradient increases the log-probability of higher-advantage actions (grad_phi log pi_phi(a_t | x_t) A_t), whereas Dreamer propagates pathwise gradients directly through the learned transition model f_theta(x_t, a_t, xi_t) and value head. |

### Evidence Boundaries

- **Boundaries:** The lecture notes that this session revisits L6–L9 to support Assignment 2 and introduces one-step critic bootstrapping and Dreamer's pathwise actor update, while explicitly deferring the full derivation of multi-step lambda-returns to after fall break; it also notes that LeWM's PushT ablation (pixel loss not helping planning) is specific to that experiment.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3–5: Flappy Bird CEM receding-horizon replanning vs. PushT full-plan execution (LeWM 2026, Fig. 5) vs. Dreamer (2020) policy/value; four agent interfaces (Representation, Dynamics, Objective, Action selection).
  - Pages 7–20: Revisit of I-JEPA (EMA + stop-gradient), LeJEPA/SIGReg (random projections h = Z u), and VAE (reparameterization + reconstruction + KL); contrast table between JEPA and VAE.
  - Pages 21–34: Training vs. planning optimization variables; LeWM (Maes et al., 2026) causal AdaLN predictor, aligned targets pred[:, :-1] vs. emb[:, 1:], no target detach (gradients through prediction and target paths), L = L_pred + 0.1 * L_SIGReg, PushT Table 7 ablation (pixel loss did not improve planning).
  - Pages 35–43: PlaNet (Hafner et al., ICML 2019) sparse Reacher reward r = 1[d <= 0.06], RSSM reward predictor r_hat_t = rho(h_t, s_t), chain-rule gradient flowing into shared latent state, joint RSSM loss (obs NLL + reward NLL + KL(q || p)), comparison table of LeWM terminal goal cost vs. PlaNet predicted return.
  - Pages 44–65: Complete CEM algorithm (indices t, h, k, i; Gaussian proposal refit = MLE over elites), worked 2-step numeric example (p_next = p + v, v_next = v + a; elites (1,-1) and (0.5,-0.5) -> mu_new = (0.75, -0.75), J = 0.175, sigma_new = (0.25, 0.25)), CEM failure modes (missing modes, Gaussian mean between incompatible good plans, model error), LeWM PushT budget (N=300, N_e=30, H=5, up to 30 rounds).
  - Pages 66–72: Dreamer (Hafner et al., ICLR 2020) vs. CEM/PlaNet comparison table; finite-horizon value bootstrapping G_hat_H(U) with worked example (H=2, gamma=0.9: Plan A (5,0) tail 0 -> 5 vs. Plan B (0,0) tail 10 -> 8.1); one-step critic target y_t = r_hat_{t+1} + gamma(1 - d_{t+1}) sg[V_psi(x_hat_{t+1})]; policy gradient recap; Dreamer pathwise actor update differentiating E[G_hat_H] through reparameterized actions, states, rewards, and values.
