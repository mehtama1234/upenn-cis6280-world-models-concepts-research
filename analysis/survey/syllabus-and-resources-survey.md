---
id: survey:syllabus-and-resources
title: "UPenn CIS 6280 (Fall 2026) — Syllabus and Resources Survey"
primary_source: "raw-material/course-homepage.html"
primary_source_sha256: "dd6b743f062cc1bf70290d96ce4928bfa94786d3b871c95e114eefb94c756d74"
structured_companion: "analysis/survey/taxonomy.json"
inspection_scope: "28_of_35_external_resources_inspected_7_metadata_only"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Video Generators, 3D Engines, and Robot Planners Share One Label Because They Solve Different Parts of the Same Physical Loop

UPenn CIS 6280 (World Models, Fall 2026, Jiatao Gu) studies how machines track hidden physical state and predict the effect of actions. Today, video generators, three-dimensional engines, robot planners, and code agents all call themselves world models while solving very different engineering problems.

This survey synthesizes the course lectures, normalizing-flow special topics, evaluation capstone, and external syllabus readings inspected directly in `raw-material/resources/fetched/*.txt` (with gated or video-only links tracked honestly as `metadata_only` and zero invented claims).

## Renderers Paint Pixels, Simulators Hold Geometry, and Planners Choose Actions

The CIS 6280 homepage treats representation, prediction, and interaction as recurring questions rather than separate phases. Every architecture makes a distinct bet on hidden state, rollout dynamics, and control.

World Labs' *A Functional Taxonomy of World Models* maps systems onto the POMDP loop:

- **Renderers** output pixels (`Genie 3`, `RTFM`). They train on abundant video and favor visual plausibility over exact physics.
- **Simulators** output persistent state (`Marble` exports Gaussian splats and collision meshes). They anchor geometry yet face scarce 3D data.
- **Planners** output actions (`OpenVLA`, `DreamZero`, latent MPC). Most demos remain limited to short-horizon lab tasks.

Fei-Fei Li (*From Words to Worlds*) notes that text models fail at distance, orientation, and mental rotation. She defines spatial world models as generative, multimodal, and interactive, bottlenecked by 3D/4D objectives and data scarcity.

## Every Part of the Course Targets One Specific Failure Mode in Physical Prediction

The syllabus divides into five themes recorded in `analysis/survey/taxonomy.json`. Each theme bottoms out in a concrete physical or mathematical limit.

### Theme 1: State-Space Foundations and Belief Inference (`L1–L4`)

Classical linear-Gaussian state-space models (LGSSMs) and Kalman filters give exact belief updates under known low-dimensional dynamics. Neural predictors handle raw cameras yet lack calibrated uncertainty or drift bounds. Production autonomy stacks still depend on explicit state estimation, deterministic step contracts, and closed-loop harnesses such as Wayve's Simulation 2.0.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 1 | POMDP Loop & Functional Taxonomy | L1, L2 | `information` | No single model delivers visual fidelity, exact state simulation, and reliable planning. |
| 2 | Trajectory Distributions & Compounding Error | L2, L3 | `feedback_or_delay` | Open-loop training masks compounding drift during closed-loop rollouts. |
| 3 | Environment Interfaces & Stateful Harnesses | L3 | `boundary_constraint` | Real robots and living cells cannot reset cleanly between trials. |
| 4 | Linear-Gaussian SSMs, Filtering & Observability | L4 | `information` | Exact Bayesian tracking breaks on high-dimensional raw camera streams. |

### Theme 2: Self-Supervised Latents and Model-Based Control (`L5–L10`)

Ha & Schmidhuber (*World Models*, 2018) paired a VAE encoder, an MDN-RNN predictor, and a tiny linear controller. DeepMind's *Imagination-Augmented Agents (I2A)* added an encoder to extract useful cues from imperfect rollouts.

Non-reconstructive systems predict compact embeddings instead of raw pixels. Examples include Yann LeCun's JEPA blueprint (inspected via Rohit Bandaru's reading; OpenReview URL is `metadata_only`), Meta AI's **V-JEPA 2**, and NYU's **DINO-WM**.

**DreamerV3** solves 150+ tasks, including collecting Minecraft diamonds from scratch, using one configuration. **DayDreamer** trains a real quadruped to walk in 1 hour. Dropping pixel decoders saves capacity, yet latent spaces risk collapse or losing fine contact edges.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 5 | Contrastive, Masked & Autoregressive Features | L5 | `information` | Static linear-probe accuracy does not guarantee predictable dynamics. |
| 6 | Joint-Embedding Predictive Models (JEPA, DINO-WM) | L6, L10 | `information` | Preventing collapse while handling stochastic multimodal futures. |
| 7 | VAEs, ELBO, Posterior Collapse & RSSM | L7, L8, L10 | `information` | Tight bottlenecks erase small objects; loose bottlenecks memorize clutter. |
| 8 | MPC, CEM, MPPI & Dreamer Imagination | L9, L10, L11 | `sample_support` | Optimizers exploit learned-model errors over long imagined horizons. |

### Theme 3: Generative Video Simulators and Fast Sampling (`L11–L14`, `ST15–16`)

Interactive video models bridge VAEs to diffusion, DDIM, flow matching, and invertible normalizing flows (Special Topics 15–16). Diffusion Forcing, Self Forcing, Causal Forcing, and Self-Forcing++ align training prefixes with live rollouts. Flow Maps, BOOT, pi-Flow, consistency models, MeanFlow, DMD, and Drifting cut sampling to 1–4 steps.

Google DeepMind's **Genie** (up to Genie 4) and Wayve's **GAIA-4** bring video models into live closed-loop interaction. However, 2D frame generation still lacks persistent 3D state and conservation laws.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 9 | Diffusion, Flow Matching & Normalizing Flows | L11, L12, ST15–16 | `waiting_or_movement` | Iterative denoising trades visual detail against live latency. |
| 10 | U-Net vs. DiT & Spatiotemporal Attention | L12, L13 | `waiting_or_movement` | Quadratic attention caps context length and causes off-screen forgetting. |
| 11 | Teacher, Diffusion & Self Forcing Stability | L13, L14 | `feedback_or_delay` | Aligning training noise with live rollouts without freezing or drift. |
| 12 | Flow Maps, MeanFlow & Interactive Simulators | L13, L14 | `waiting_or_movement` | Distilling to 1–4 steps while keeping action responsiveness intact. |

### Theme 4: Spatial 3D/4D and Scientific World Models (`L15–L16`)

Point clouds, meshes, voxels, NeRFs, 3D Gaussian splats, pointmaps, and 4D point tracks (**PointWorld**) anchor scenes in metric space. World Labs' **Marble** exports Gaussian splats and collision meshes. GenBio AI's **AIDO Cell** extends persistent multi-scale state to whole-cell biology.

Digital twins, robotics, driving, and biology demand collision-safe, editable state. Annotated 3D and multi-physics datasets remain orders of magnitude scarcer than 2D video.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 13 | Points, Meshes, NeRF, 3DGS & 4D Trajectories | L15 | `boundary_constraint` | Balancing differentiability with watertight, collision-safe geometry. |
| 14 | Pointmaps, Native 3D Generation, Marble & PointWorld | L16 | `sample_support` | Severe scarcity of 3D/4D geometry and contact datasets. |
| 15 | Multi-Scale Scientific & Driving Simulators | L15, L16 | `boundary_constraint` | Propagating interventions coherently across coupled physical scales. |

### Theme 5: Robotics, World-Action Models, Agents and Evaluation (`L17–L19`, `TBD`)

Robot control spans classical physics MPC (MIT Cheetah 3), sensorimotor self-supervision, VLA policies (**OpenVLA**), World-Action Models (**DreamZero**, Zhang et al.), and code world models. In Jitendra Malik's work, a legged robot predicts leg depth 1.5 seconds ahead from proprioception.

**DreamZero** runs a 14B autoregressive video diffusion backbone at 7 Hz closed-loop. It delivers over 2x generalization over VLAs on unseen tasks. It also gains over 42% from 10–20 minutes of video-only demos and adapts to the YAM robot in 30 minutes of play.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 16 | Proprioception, Classical MPC, DayDreamer & Sim-to-Real | L17 | `sample_support` | Closing contact-rich sim-to-real gaps without hardware damage. |
| 17 | VLA Policies (OpenVLA) vs. World-Action Models (DreamZero) | L18 | `feedback_or_delay` | Balancing dense video dynamics against real-time control clocks. |
| 18 | Executable Code World Models, Agentic RL & Evaluation | L19, TBD | `incentive_or_proxy_gap` | Proving downstream control utility rather than proxy pixel scores. |

## Separate Research Communities Keep Running Into the Exact Same Bottlenecks

Inspected tutorials connect previously siloed communities: CVPR 2025, Mila 2026, Dong et al. (*Awesome World Models*), Zhang et al. (*From World Models to World Action Models*), CMU 10-x23, and Stanford CS234 (Shane Gu, 2026). Stanford CS234 links prediction to Solomonoff induction, three levels of predictability maximization, and Contact Invariant Optimization.

Unfetched syllabus links stay marked `metadata_only` with zero invented claims: Richard Sutton's PDF (`error:URLError`), Yann LeCun's OpenReview URL (verification gate), and talks by Sutskever/Huang (GTC 2023), Fei-Fei Li (TED 2024), and LeCun (RAISE 2026, AFOSR 2024, IHES 2023).

## Every Flagship System Trades State Fidelity Against Data Abundance and Control Speed

Every flagship system studied in the course makes an explicit engineering trade-off across state representation, data availability, and live control speed:

| System | Functional Role | State Space | Verified Capability (Inspected Text) | Primary Limit |
|---|---|---|---|---|
| **DreamerV3** | Simulator + Planner | Normalized latent RSSM | Solves 150+ tasks with one config; collects Minecraft diamonds from scratch. | `sample_support` |
| **DayDreamer** | Simulator + Planner | Online latent RSSM | Walks a real quadruped in 1 hour; adapts to pushes in 10 minutes. | `sample_support` |
| **V-JEPA 2** | Latent Predictor + Planner | Video joint embeddings | Zero-shot robot pick-and-place after fine-tuning on 62h Droid data. | `information` |
| **DINO-WM** | Latent Predictor + Planner | Frozen DINOv2 patches | Zero-shot planning across 6 environments without reward models. | `information` |
| **Genie** | Interactive Renderer | Generative video model | Live interactive world editing from text and user controls. | `waiting_or_movement` |
| **Marble** | Renderer + 3D Simulator | 3DGS + collision meshes | Generates editable persistent 3D worlds for robotics and graphics. | `boundary_constraint` |
| **GAIA-4** | Driving Simulator | Raw sensor world model | Counterfactual closed-loop driving validation under world-on-rails. | `feedback_or_delay` |
| **AIDO Cell** | Scientific Simulator | Persistent whole-cell state | Decodes coherent multimodal assays across DNA-to-cell scales. | `boundary_constraint` |
| **OpenVLA** | Planner (VLA Policy) | 7B action policy | Generalist manipulation pretrained on 970k Open X-Embodiment episodes. | `sample_support` |
| **DreamZero** | Joint WAM | 14B video + action backbone | 7 Hz control; >2x generalization over VLAs; adapts in 30 min play. | `feedback_or_delay` |

## Every Obstacle in the Syllabus Bottoms Out in a Concrete Physical or Information Limit

Every technical failure across the syllabus traces back to one of the underlying physical or information limits:

| Fundamental Limit | Subthemes | Core Physical or Mathematical Bottleneck |
|---|---|---|
| `information` | 1, 4, 5, 6, 7 | Hidden velocity, mass, and occlusion must be inferred from noisy partial observations. |
| `waiting_or_movement` | 9, 10, 12 | Iterative denoising and quadratic attention block 7–30 Hz interactive control. |
| `feedback_or_delay` | 2, 11, 17 | Closed-loop rollouts feed prediction errors back as inputs, amplifying drift. |
| `sample_support` | 8, 14, 16 | 3D physics assets and robot logs are far scarcer than internet video. |
| `boundary_constraint` | 3, 13, 15 | Rigid geometry, contact laws, and non-resettable state break 2D pixel models. |
| `incentive_or_proxy_gap` | 18 | Visual metrics (FVD/LPIPS) reward pretty hallucinations over control utility. |

The TBD evaluation capstone targets `incentive_or_proxy_gap` directly. Visual beauty never guarantees physical utility. Open-loop replay also hides closed-loop failure, while planners actively exploit simulator errors under shift.

## World Models Sit at the Intersection of Optimal Control, RL, Geometry, and Verifier-Grounded Agents

World models draw directly on optimal control, reinforcement learning, geometric deep learning, and self-improving agents across sibling course repositories:

| Sibling Repository | CIS 6280 Lectures | Concrete Anchors | Conceptual Connection |
|---|---|---|---|
| `stanford-aa203-optimal-learning-control-concepts-research` | L4, L9, L17 | `dynamic-programming.json`, `costate-adjoint-variable.json`, `behavioral-cloning.json` | Connects LGSSM planning, MPC/CEM, and VLA imitation to Bellman DP and adjoints. |
| `rl-first-principles` | L2, L3, L10, L11, L19 | `bellman-backup.json`, `exploration-and-coverage.json`, `llm-post-training.json` | Grounds Dreamer value learning and agentic RL in Bellman backups and coverage. |
| `ammi-geometric-deep-learning-2022` | L5, L15, L16 | `geometric-priors-symmetry.json`, `geometric-message-passing.json` | Supplies equivariance and message passing for 3D/4D point clouds and meshes. |
| `stanford-cs329a-self-improving-ai-agents-concepts-research` | L9, L19, TBD | `test_time_compute.json`, `process_supervision.json` | Connects test-time planning and code world models to verifier-grounded feedback. |
| `stanford-course-concepts-research` | L8, L12, L13, L18, L19 | `attention.json`, `credit_assignment.json`, `cs224r-offline-rl.json` | Bridges DiT attention, imagination credit assignment, and offline trajectory training. |
| `eigensteve-concepts-research` | L4, L9, L17 | `cb-003-stability-eigenvalues.json`, `cb-006-controllability-eigenvalue-placement.json` | Anchors state-space observability, Kalman filtering, and MPC in linear stability. |
