# Why World Models Split Between Visual Renderers, 3D Simulators, and Fast Control Planners

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Deck Grounding:** UPenn CIS 6280 (*World Models*) — 8 deep surveys (`research/deep-surveys/*.md`) and 8 verified labs (`data/exports/lab-verification-results.json`).

**Why can a world model generate crisp video frames yet still steer a robot into failure, and what eight structural fixes turn passive predictors into reliable control systems?**

---

## Slide 1 — The Core Problem: Visual Fidelity Lies
- **Question:** Why do world models that score highest on visual sharpness fail on closed-loop control?
- **Mechanism:** Video scores reward sharp textures even when objects shrink, vanish behind occluders, or ignore robot actions.
- **Lab Proof (`lab08_visual_proxy_vs_physics_eval`):** Picking by visual aesthetics chooses a 2D renderer (`31.0%` closed-loop success) over a grounded 3D world-action model (`92.0%`), losing `61.0` percentage points.

---

## Slide 2 — Closed-Loop Belief Filtering Beats Open-Loop Rollouts
- **Question:** Why do open-loop physics rollouts drift even from a known start?
- **Mechanism:** Sensing noise, contact boundaries, and `50–100 ms` loop delays compound without measurement updates; Kalman filtering recovers hidden velocity from position-only observations ($P_{vp}^- = 1 \implies K_1 = [3/4, 1/4]^T$).
- **Lab Proof (`lab05_kalman_belief_filter`):** Kalman filtering reaches `0.2208` position RMSE vs. `0.4507` raw sensing and `3.3985` open-loop rollout.

---

## Slide 3 — Latent Prediction (JEPA) Preserves Controllable Contact
- **Question:** Why does pixel reconstruction ignore the small contact edges that govern manipulation?
- **Mechanism:** Pixel squared error weights large backgrounds up to **90x** more than small contact regions; JEPA predicts compact latent embeddings with anti-collapse guards (DINO, VICReg, SIGReg).
- **Lab Proof (`lab01_latent_jepa`):** Under `18.61x` distractor variance, pixel reconstruction captures `0/2` controllable dimensions (`MSE 1.0`) vs. `2/2` for latent prediction (`MSE 0.0001`).

---

## Slide 4 — Tail-Value Bootstrapping and Amortized Dreamer Escape the Search Wall
- **Question:** Why does online search break real-time budgets and miss delayed rewards?
- **Mechanism:** Online CEM pays $I \times N \times M \times H$ rollouts per tick, and short horizons greedily miss delayed payoffs; Dreamer trains actor and critic networks in imagined rollouts with terminal tail value $V_\psi(x_H)$.
- **Lab Proof (`lab06_horizon_myopia_dreamer`):** Adding $V_\psi(x_H)$ flips choice from myopic Plan A (`5.0`) to Plan B (`8.1`), while Dreamer cuts test-time search from `45,000` rollout steps to `1`.

---

## Slide 5 — Self-Forcing and 2-Step Flow Maps Stabilize Interactive Video
- **Question:** Why do video generators drift on their own outputs and run too slowly for live control?
- **Mechanism:** Teacher Forcing never trains recovery from self-errors; Self Forcing trains causally on self-rollout prefixes, and Flow Maps ($F_{s,t}$) collapse 50 ODE steps into 2 jumps.
- **Lab Proof (`lab02_video_self_forcing`):** Self Forcing cuts 50-step error from `4.2374` to `0.3806`; a 2-step Flow Map reaches `0.0064` error (vs. `0.02` for 50-step Euler and `0.5183` for 2-step Euler).

---

## Slide 6 — Exact Likelihood Blocks Planner Hallucinations
- **Question:** How can a planner distinguish valid multi-branch futures from blurred averages?
- **Mechanism:** Step-by-step invertible flows (TARFlow, STARFlow FID `2.40`, STARFlow-V VBench `78.67/79.70`) compute exact $\log p_\theta(x_{t+1} \mid h_t, a_t)$; NFWM geometry shaping lifts Push-T success from `34%` to `86%`.
- **Lab Proof (`lab07_normalizing_flow_ood_likelihood`):** Exact log-likelihood separates valid branches (`-0.562`) from blurred means (`-16.196`) and out-of-distribution teleports (`-65.868`) by a `15.633` margin.

---

## Slide 7 — Persistent 3D Point Anchors Fix Loop-Closure Drift
- **Question:** Why do 2D video rollouts forget object positions after a 360-degree camera orbit?
- **Mechanism:** 2D frames project 3D scenes ($P_{\text{cam}} = K[R \mid t]$) and entangle camera motion with geometry; PointWorld anchors scene and robot points in a shared 3D frame.
- **Lab Proof (`lab03_spatial_3d_loop_closure`):** Persistent 3D anchors cut 360-degree loop-closure error by `10.96x` (`1.02 px` vs. `11.21 px`).

---

## Slide 8 — Decoupled Fast-WAM and Executable Code Meet Real-Time Clocks
- **Question:** How can video prediction shape robot control without slowing down the motor loop?
- **Mechanism:** Fast-WAM co-trains visual prediction offline and decodes actions directly at test time (`190 ms` vs. `810 ms` synchronous imagine-then-act); Executable Code World Models (WorldCoder, CWM 32B) ground transitions in interpreter checks.
- **Lab Proof (`lab04_wam_latency_sim2real`):** `190 ms` Fast-WAM holds tracking cost at `0.0162` under a `0.45x` friction shift vs. `2.062` for `810 ms` slow WAM and `0.1452` for nominal VLA.

---

## Slide 9 — Evidence Boundaries
- Each simulation check is a reproducible pure-Python experiment grounded in verified CIS 6280 lectures and fetched papers.
- Unifying photorealistic rendering, persistent 3D/4D contact physics, and sub-200ms physical control in unstructured environments remains an open research problem.
