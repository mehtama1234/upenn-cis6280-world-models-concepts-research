---
id: "course_concept:cis6280-l09-planning-control-mpc-cem-mppi"
title: "Planning and Control with World Models: MPC, CEM, and MPPI"
source: "raw-material/extracted/lecture-09-planning-control-world-models.txt"
sha256: "545fd54a9e87aa0e4a35873d51d64448dcd19b9d3f40dcee69df00dff2516896"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Planning and Control with World Models: MPC, CEM, and MPPI

Once a world model is trained, an agent can freeze its weights and plan actions right now. Model Predictive Control (MPC) searches over candidate action sequences inside the frozen model. It runs only the start of the winning plan, checks real sensors, and replans. Every real-time planner faces a strict waiting-and-compute limit.

## Why Freeze the World Model and Optimize Actions Instead of Weights?

Model training and action planning optimize completely different variables. During training, recorded actions stay fixed while we update model weights `theta` to cut prediction error. During planning, weights `theta` stay frozen. Instead, we search over an `H`-step action sequence `A` to minimize a task cost `J(A)`.

Consider Lecture 9's arrive-and-stop cost:

`J = (p_H - 1)^2 + v_H^2 + 0.1 sum a_j^2`

This score rewards reaching position `1` with zero final speed while keeping effort small. Testing candidate sequences inside the frozen model discovers accelerating and then braking before touching real motors.

## Why Throw Away Most of the Plan After Executing Only K Steps?

An MPC planner solves for a full `H`-step action plan. Yet it usually executes only the first `K` steps, often `K = 1`. It then observes the real outcome and replans from scratch.

Short execution prefixes guard against external disturbances and model drift. When wind nudges a drone or surface grip shifts, fresh sensor clues reset the starting state before errors pile up.

Here we hit the root waiting-or-movement limit. Total rollout work before every decision deadline scales as `I` search rounds times `N` candidate plans times `M` sampled futures times `H` horizon steps. Running a longer chunk `K` saves planning calls. For example, LeWorldModel runs `K = H = 5` model steps, or `25` environment steps. Yet longer chunks force blind movement for longer before new feedback arrives.

## Why Do CEM and MPPI Often Beat Action-Gradient Descent in Learned Models?

If the world model is differentiable, projected action-gradient planning updates actions along negative cost gradients while clipping into valid action bounds. In practice, gradient planning often stalls in local minima around obstacles. It also suffers vanishing or exploding rollout gradients and amplifies model-gradient errors.

Gradient-free sampling planners avoid brittle derivatives:

- Cross-Entropy Method (CEM): sample `N` plans from a Gaussian proposal and score their rollouts. Keep the `N_e` lowest-cost elites and refit the Gaussian mean and variance over `I` rounds. Use smoothing `alpha` and a variance floor `v_min` so the search does not collapse too early.
- Model Predictive Path Integral (MPPI): add Gaussian noise `eps_i` to a nominal plan `A_bar`. Score each noisy rollout and weight perturbations exponentially by temperature `tau`. Update the nominal plan using that weighted average.

With rollout costs `0`, `1`, and `3`, MPPI assigns smooth weights `0.705`, `0.259`, and `0.035`. Note that Gaussian perturbations fit continuous actions, not discrete action IDs such as IRIS.

## Why Must Planners Distinguish Stochastic Rollouts from Candidate Action Sampling?

Sampling candidate actions explores different moves. Sampling stochastic futures averages uncertainty for one fixed move. Evaluating cost at the single average future `J(E[S])` is wrong because of the Jensen gap.

Lecture 9 shows this with two simple plans. Plan A scores `0` half the time and `10` half the time, giving expected cost `5`. Plan B scores `4` every time, giving expected cost `4`. In an LGSSM, exact expected quadratic cost explicitly adds uncertainty trace `tr(P_j)` beside mean error. That term penalizes risky high-variance paths automatically.

## Why Does One Shared MPC Loop Span Many World-Model Systems?

Modern systems reuse the exact same MPC loop while swapping only the model and cost:

- V-JEPA 2-AC minimizes L1 feature distance to a goal image using CEM with `K = 1`.
- LeWorldModel minimizes squared L2 feature distance using CEM with `H = K = 5` model steps.
- PlaNet maximizes predicted RSSM rewards using CEM.
- TD-MPC uses MPPI to maximize discounted predicted rewards plus a learned terminal value `Q_H`.

Lecture 9 isolates five closed-loop failure causes: wrong objective (such as full-cup ambiguity), missing state information, model hallucination (such as PETS pushing a box through a wall), nonconvex search failure, and execution lag or short-horizon dead ends.

## A Concrete Worked Example

Trace one CEM round on Lecture 9's 2-step arrive-and-stop task with `N = 4` candidates and `N_e = 2` elites:

- Plan `(0, 0)` scores cost `1.00`.
- Plan `(1, 1)` overshoots and scores `4.20`.
- Plan `(1, -1)` accelerates then brakes and scores `0.20`.
- Plan `(0.5, -0.5)` scores `0.30`.

CEM keeps the two elites `(1, -1)` and `(0.5, -0.5)`. Refitting gives new mean `mu_0 = (0.75, -0.75)` and variance `v_0 = (0.0625, 0.0625)`. That new mean lowers cost to `0.175`. Running this search online every tick is costly. In `lab06_horizon_myopia_dreamer`, online CEM takes `45,000` rollout steps per tick versus `1` step for an amortized policy.

## What Would Prove This Explanation Wrong?

Compare receding-horizon replanning (`K = 1`) against open-loop chunk execution (`K = H`) on a physical obstacle task. Vary the rollout budget `(I, N, H)` across trials. If larger `K` never raises real collisions under disturbances, short horizons always escape dead ends, and wall-clock search never misses control deadlines, this limit is not binding.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-09-planning-control-world-models.txt` (pages 13–56, complete read).
- Lab verification: `data/exports/lab-verification-results.json` (`lab06_horizon_myopia_dreamer`).
- Key sections: arrive-and-stop cost and MPC (pages 13–23), CEM example (pages 24–28), MPPI weights (pages 29–31), Jensen gap (pages 32–39), system comparison (pages 40–49), and failure diagnosis (pages 50–56).
- Boundary: Gaussian CEM and MPPI assume continuous actions and still suffer finite-horizon blindness without a terminal value function.
