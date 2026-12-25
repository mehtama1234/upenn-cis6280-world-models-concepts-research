# Why World Models Must Trade Pixel Realism for Physical Persistence, Exact Likelihood, and Real-Time Control

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Grounding:** UPenn CIS 6280 (*World Models*) — 8 deep surveys (`research/deep-surveys/*.md`) and 8 deterministic verification labs (`labs/lab01`–`lab08`, `data/exports/lab-verification-results.json`).

**Why do world models that look sharpest on single video frames often fail hardest when an agent uses them to act in the physical world, and how do eight core mechanisms close the gap between passive rendering and real-time control?**

## 1. Executive Thesis: The Three-Axis Fault Line
Across 19 lectures, a 90-slide special topic, and 35 syllabus resources in CIS 6280, world modeling splits along three competing axes:
1. **Visual Realism (Renderers such as Genie):** Abundant 2D internet video produces crisp frames, yet lacks 3D object permanence and physical conservation.
2. **Spatial and Physical Persistence (Simulators such as Marble, GAIA-4, PointWorld, AIDO Cell Simulator):** Persistent 3D coordinates and physical laws preserve geometry across viewpoints, yet face acute 3D and scientific data scarcity.
3. **Closed-Loop Control Speed (Planners and Latent Control Models such as DreamerV3, DayDreamer, V-JEPA 2, DINO-WM, Fast-WAM):** Compact state representations enable millisecond decisions, yet risk discarding small contact edges or exploiting simulator blind spots.

No single system in the syllabus solves all three axes at once. Every architectural advance in the course removes a specific bottleneck—information loss, feedback delay, waiting time, or proxy mismatch—measured directly in our eight deterministic verification labs.

## 2. The Eight Core Mechanisms and Lab Evidence

### 2.1 Closed-Loop Belief Filtering vs. Open-Loop Rollouts (`lab05_kalman_belief_filter`)
Physical agents face partial camera views, irreversible contact, and `50–100 ms` loop delays (Lectures 1–4). Open-loop physics rollouts drift rapidly when parameters or contact modes shift. Exact Linear-Gaussian State-Space Model (LGSSM) belief filtering recovers hidden velocity from position-only measurements ($P_{vp}^- = 1 \implies K_1 = [3/4, 1/4]^T$). In `lab05_kalman_belief_filter`, closed-loop Kalman filtering cuts position RMSE to `0.2208`, compared to `0.4507` for raw noisy sensing and `3.3985` for open-loop rollout.

### 2.2 Latent Prediction (JEPA) vs. Pixel Reconstruction (`lab01_latent_jepa`)
Raw pixel squared error weights large high-variance backgrounds up to **90x** more heavily than small contact boundaries in tasks such as PushT (Lecture 6). Joint-Embedding Predictive Architectures (JEPA, DINO, VICReg, SIGReg/LeJEPA) predict compact representations instead of pixels while guarding against constant-output collapse. In `lab01_latent_jepa`, under `18.61x` distractor variance, pixel reconstruction captures `0/2` controllable dimensions (`MSE = 1.0`), while action-conditioned latent prediction captures `2/2` (`MSE = 0.0001`).

### 2.3 Amortized Imagined Policy Learning vs. Online Latent Search (`lab06_horizon_myopia_dreamer`)
Online sampling planners such as Cross-Entropy Method (CEM) and MPPI pay $I \times N \times M \times H$ world-model rollouts at every control tick (`45,000` rollout steps per tick in `lab06_horizon_myopia_dreamer`), while short horizons miss delayed rewards (Lectures 7, 9, 10). Dreamer escapes both walls by training actor and critic networks inside imagined RSSM trajectories with terminal tail-value bootstrapping $V_\psi(x_H)$. In `lab06_horizon_myopia_dreamer` ($H=2, \gamma=0.9$), short-horizon search without a tail value picks myopic Plan A (`5.0` vs. `0.0`); adding $V_\psi(x_H)$ flips the choice to Plan B (`8.1` vs. `5.0`) while cutting test-time search from `45,000` steps to `1`.

### 2.4 Self-Forcing and Few-Step Flow Maps (`lab02_video_self_forcing`)
Bidirectional video diffusion models fail during live step-by-step rollouts for two reasons: Teacher Forcing never trains the model to recover from its own errors, and multi-step ODE integration is too slow for interactive frame rates (Lectures 11–14). Self Forcing trains causally on self-generated prefixes with a rolling key-value cache, while Flow Maps ($F_{s,t}$) and MeanFlow collapse 50 integration steps into 2 jumps. In `lab02_video_self_forcing`, Self Forcing cuts 50-step rollout error from `4.2374` (Teacher Forcing) to `0.3806`, and a 2-step Flow Map reaches `0.0064` error (outperforming 50-step Euler at `0.02` in 25x fewer steps, whereas 2-step Euler degrades to `0.5183`).

### 2.5 Exact-Likelihood Normalizing Flows (`lab07_normalizing_flow_ood_likelihood`)
Diffusion and flow-matching models cannot cheaply score the exact continuous log-likelihood $\log p_\theta(x_{t+1} \mid h_t, a_t)$ of an arbitrary candidate state (Special Topic, 90 slides). Step-by-step invertible flows (TARFlow, STARFlow FID `2.40`, STARFlow-V VBench `78.67/79.70`) restore exact likelihoods via triangular Jacobians, and Normalizing Flow World Models (NFWM) add inverse-dynamics geometry shaping to lift Push-T planning from `34%` to `86%` and achieve `0.97` 6-step collision readout on Flappy Bird. In `lab07_normalizing_flow_ood_likelihood`, exact log-likelihood separates valid multi-branch outcomes (`-0.562`) from impossible blurred mean states (`-16.196`) and out-of-distribution teleports (`-65.868`), preserving a `15.633` margin.

### 2.6 Persistent 3D Point Anchors (`lab03_spatial_3d_loop_closure`)
A 2D video frame is only a camera projection ($P_{\text{cam}} = K[R \mid t]$) of a 3D scene (Lectures 15–16). Predicting in 2D image space entangles camera motion with object geometry, causing loop-closure drift when a camera orbits 360 degrees. PointWorld embeds scene points and robot forward-kinematics points in one shared 3D frame with movement-weighted loss. In `lab03_spatial_3d_loop_closure`, persistent 3D point anchors cut 360-degree loop-closure reprojection error by `10.96x` (`1.02` pixels vs. `11.21` pixels for 2D rollouts).

### 2.7 Decoupled Real-Time World-Action Models and Executable Code (`lab04_wam_latency_sim2real`)
Synchronous imagine-then-act loops (`810 ms` in Fast-WAM) violate real-time robot control clocks (Lectures 17–19). Fast-WAM co-trains future visual prediction during training so video shapes representations, then decodes actions directly at test time (`190 ms`), while LingBot-VA overlaps imagination asynchronously. In `lab04_wam_latency_sim2real`, 3 ticks of synchronous imagination delay degrade tracking cost to `2.062`, whereas `190 ms` direct decoding keeps cost at `0.0162` under a `0.45x` friction shift (vs. `0.1452` for a nominal VLA). In programmatic domains, Executable Code World Models (WorldCoder, CWM 32B) replace fluent text self-evaluation with deterministic interpreter checks that immediately expose counterexamples.

### 2.8 Closed-Loop Utility vs. Visual Proxy Scores (`lab08_visual_proxy_vs_physics_eval`)
Standard video scores (FID, aesthetic preference) reward sharp textures even when objects shrink, vanish behind occluders, or ignore actions (Capstone Survey). In `lab08_visual_proxy_vs_physics_eval`, selecting a world model by visual aesthetics picks a glossy 2D renderer (`31.0%` closed-loop success) instead of a physically grounded 3D world-action model (`92.0%` closed-loop success), losing `61.0` percentage points to the visual-proxy gap.

## 3. Summary Verification Table

| Lab ID | Mechanism Tested | Key Baseline Metric | Key Proposed Metric |
| :--- | :--- | :--- | :--- |
| `lab01_latent_jepa` | Latent prediction vs. pixels | `0/2` dims (`MSE 1.0`) | `2/2` dims (`MSE 0.0001`) |
| `lab02_video_self_forcing` | Self Forcing + 2-step Flow Map | `4.2374` TF / `0.5183` 2-step Euler | `0.3806` SF / `0.0064` Flow Map |
| `lab03_spatial_3d_loop_closure` | Persistent 3D point anchors | `11.21 px` (2D rollout) | `1.02 px` (`10.96x` reduction) |
| `lab04_wam_latency_sim2real` | Direct Fast-WAM vs. slow imagine | `2.062` (`810 ms` slow WAM) | `0.0162` (`190 ms` Fast-WAM) |
| `lab05_kalman_belief_filter` | Closed-loop Kalman belief filter | `3.3985` open-loop / `0.4507` raw | `0.2208` RMSE |
| `lab06_horizon_myopia_dreamer` | Tail-value bootstrapping + Dreamer | `5.0` myopic / `45,000` steps | `8.1` bootstrapped / `1` step |
| `lab07_normalizing_flow_ood_likelihood` | Exact flow log-likelihood | `-16.196` blur / `-65.868` OOD | `-0.562` valid (`15.633` margin) |
| `lab08_visual_proxy_vs_physics_eval` | Closed-loop utility vs. visual score | `31.0%` visual top model | `92.0%` utility top model (`+61 pts`) |

## 4. What Evidence Does Not Establish
Each simulation check is a reproducible pure-Python experiment grounded in the CIS 6280 lectures and fetched papers. Local evidence does not establish that any single existing architecture unifies photorealistic rendering, persistent 3D/4D contact physics, and sub-200ms physical robot control across unstructured real-world environments without human-verified benchmarks.
