# Planning and Control with World Models: MPC, CEM, and MPPI

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l09-planning-control-mpc-cem-mppi`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-09-planning-control-world-models.txt`
- **SHA-256:** `545fd54a9e87aa0e4a35873d51d64448dcd19b9d3f40dcee69df00dff2516896`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** To turn a learned world model into closed-loop control, Model Predictive Control (MPC) freezes the world-model parameters theta and searches directly over candidate action sequences A = (a_t, ..., a_{t+H-1}) using predicted task costs—via sample-based Cross-Entropy Method (CEM, refitting a Gaussian proposal to elite plans), Model Predictive Path Integral control (MPPI, updating a nominal plan by cost-weighted perturbations), or projected action-gradient descent—then executes only the first K steps, observes the real outcome, and replans.
2. **Why it helps:** Testing candidate action sequences inside the frozen model before touching the real environment lets the agent compare consequences (such as accelerating then braking to arrive stopped) without real-world trial-and-error damage, while executing a short prefix K and replanning after fresh observations corrects drift from model errors or disturbances.
3. **Why that matters (`waiting_or_movement` limit):** Online planning faces a hard real-time computation and feedback trade-off: total rollout work scales as I search rounds x N candidate plans x M sampled futures x H horizon steps before every decision deadline. Executing a longer action chunk K (such as LeWorldModel's K = H = 5 model steps = 25 environment steps) saves planning calls but forces the agent to wait longer before new sensor feedback can correct a wrong trajectory.
4. **Simple picture:** Driving a twisting mountain road at night: before turning the wheel, you mentally trace several steering paths over the next few seconds, pick the smoothest one, turn the wheel for just a moment, look at the road again, and re-plan—because waiting too long to look again sends you off the shoulder, while thinking too long misses the turn.
5. **Disproof test:** Compare receding-horizon replanning (K = 1) against open-loop chunk execution (K = H) and vary the rollout budget (I, N, H) on a physical obstacle task (like pushing a box around a wall): if increasing K causes real-world collisions due to delayed feedback, or if a planner with a short horizon H chooses a dead-end push toward the wall while a longer horizon H or subgoal escapes it, or if wall-clock planning time exceeds the control interval, the computation-versus-feedback limit is binding.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `plan`, `try`, `best`, `replan`, `deadline`
- **Question & purpose:** How can an agent use a frozen internal simulator to choose actions right now, and why does it throw away most of its plan after taking just one step?
- **Plain answer:** With the internal simulator held fixed, the agent can try many candidate action sequences before moving in the real world. It scores each imagined plan against a goal, keeps the best choices, and narrows the search. One search style refits a cloud of guesses around the top plans. Another averages nudges weighted by how low their cost was. Every search must beat a real-time deadline, and no simulator is exact. So the agent runs only the start of the plan, checks what really happened, and starts a fresh replan.
- **Answer-changing condition:** Even the best search rule fails if the simulator wrongly predicts a box passes through a wall. It also fails if the look-ahead window is too short to see around an obstacle, or if the search misses the action deadline.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A GPS navigation app plotting a route across town: it checks many street paths in advance, gives you the very next turn, and immediately recalculates whenever traffic or a missed turn changes where you actually are.
- **What the analogy does NOT preserve:** A road map is accurate and fixed with known street topology, whereas a learned latent world model can hallucinate physically impossible motion (such as pushing a box straight through a wall), its goal cost in feature space can be sensitive to camera viewpoint, and sampling actions in continuous high-dimensional space can miss narrow detours.
- **Unfamiliar transfer puzzle:** A drone delivery controller plans a 10-second flight path around wind gusts using a learned physics simulator. To save onboard compute, an engineer changes the drone from executing 0.2 seconds of each plan before replanning to executing 4 full seconds before checking GPS again. What failure mode does this introduce, and how does it trade off against compute time?
- **Same mechanism:** Increasing the execution interval K cuts the number of planning calls per minute (saving compute proportional to I x N x M x H per call), but lengthens the blind waiting interval before real observations reset the state—allowing unmodeled wind gusts and simulator drift to push the drone off course before it can replan.

### Transfer Rubric

- **Strong:** Clearly distinguishes prediction horizon H (10 seconds) from execution interval K (0.2s vs. 4s), explaining that larger K saves planning compute per unit time but delays sensor feedback so wind disturbances and model errors compound uncorrected during the 4-second blind window.
- **Partial:** States that 4 seconds is too long without checking GPS, but does not connect this to the compute-versus-feedback trade-off (I x N x M x H rollout work vs. execution chunk K).
- **Misconception:** Believes that a 10-second look-ahead horizon H guarantees safe flight for 4 seconds without feedback, or confuses executing a longer chunk K with increasing the prediction horizon H.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **MPC (Model Predictive Control), Horizon H, and Execution Interval K** | Re-solving for an H-step action sequence A* at decision time t with fixed model parameters theta, executing only the first K steps (often K = 1), observing the real outcome, and replanning. |
| **CEM (Cross-Entropy Method)** | A gradient-free planner that samples N candidate plans from a Gaussian proposal, rolls them out, keeps the N_e lowest-cost elites, and refits the proposal mean and variance (with smoothing alpha and variance floor v_min) over I rounds. |
| **MPPI (Model Predictive Path Integral Control)** | A gradient-free planner that perturbs a nominal action plan A_bar by Gaussian noise eps_i, computes temperature-scaled exponential weights w_i from corrected rollout costs S_tilde_i, and updates the plan by their weighted average. |
| **Projected Action-Gradient Planning** | Backpropagating task cost through a differentiable rollout to update actions A <- Pi_{A^H}(A - eta grad_A J(A; theta)) while holding model weights theta fixed; vulnerable to local minima, vanishing/exploding rollout gradients, and model-gradient error. |
| **Visual Goal Cost vs. Learned Reward / Terminal Value (V-JEPA 2-AC, LeWorldModel, PlaNet, TD-MPC)** | Scoring imagined endpoints by feature distance to an encoded goal image (L1 in V-JEPA 2-AC, squared L2 in LeWorldModel) versus summing predicted rewards (PlaNet RSSM) plus a learned terminal value Q_H (TD-MPC). |

### Evidence Boundaries

- **Boundaries:** The lecture emphasizes that CEM, MPPI, and gradient planning all optimize actions with fixed model weights, that sampling candidate actions is distinct from sampling multiple stochastic futures of one plan, and that Gaussian action perturbations should not be applied unchanged to discrete action IDs (as in IRIS).
- **Verification script:** `none`
- **Source spans:**
  - Pages 13–23: Arrive-and-stop cost J = (p_H - 1)^2 + v_H^2 + 0.1 sum a_j^2; prediction loss (change theta) vs. planning cost (change A, fix theta); LGSSM exact expected quadratic cost J(A) = sum [||mu_j - g||^2 + tr(P_j)] + lambda sum ||a_{t+j}||^2; MPC loop and horizon H vs. execution interval K.
  - Pages 24–28: CEM algorithm with worked 4-candidate example ((0,0)->1.00, (1,1)->4.20, (1,-1)->0.20, (0.5,-0.5)->0.30; elites give mu_0 = (0.75, -0.75), v_0 = (0.0625, 0.0625), mean cost 0.175); smoothing alpha and variance floor v_min.
  - Pages 29–31: MPPI (Williams et al.) A_i = A_bar + eps_i, weights w_i = exp(-(S_tilde_i - beta)/tau) / sum exp(...), illustrative weights (0->0.705, 1->0.259, 3->0.035), update A_bar_new = A_bar + sum w_i eps_i.
  - Pages 32–39: Differentiable trajectory gradients d s_H / d a_j, projected gradient updates into box bounds, reparameterized stochastic rollouts, limits (local minima, vanishing/exploding gradients, model error), Jensen gap E[J(S)] != J(E[S]) with Plan A (0 or 10 -> E=5) vs. Plan B (4 or 4 -> E=4).
  - Pages 40–49: Shared planning interface across V-JEPA 2-AC (L1 goal distance, CEM, K=1), LeWorldModel (squared L2 goal distance, CEM, H=K=5 model steps = 25 env steps), PlaNet (RSSM prior rollouts + predicted rewards + CEM), World Models (2018) CMA-ES vs. online extension, TD-MPC (MPPI + gamma^j r_j + gamma^H Q_H), IRIS discrete actions.
  - Pages 50–56: Full-cup objective ambiguity; PETS (Chua et al.) box-through-wall model error; nonconvex obstacle search; short-horizon dead end; rollout compute budget proportional to I x N x M x H; 5-part closed-loop failure diagnosis table (Objective, Information, Model, Search, Execution).
