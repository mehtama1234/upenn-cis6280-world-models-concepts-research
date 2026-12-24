# UPenn CIS 6280 World Models: Plain-English Trends & Subtrends Atlas

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

## Theme 1: Latent Predictive World Models (JEPA & V-JEPA 2)
*Predicting abstract state features instead of every pixel eliminates wasted texture compute.*

### V-JEPA & V-JEPA 2 Self-Supervised Video Prediction (`information`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Masking video blocks in latent space learns physical motion without reconstructing background noise.
- **What happens:** V-JEPA 2 predicts masked future feature blocks from raw video and plans robot actions in latent space.
- **Why it works:** Ignoring unpredictable texture pixels focuses capacity on object permanence and rigid motion.
- **Why it breaks (`information`):** Collapse happens if the encoder outputs constant vectors unless stop-gradient or target EMA prevents it.
- **How to prove it wrong:** Compare 3-second action-planning accuracy of pixel-MSE predictors versus V-JEPA 2.
- **Verified source:** V-JEPA (`arXiv:2404.08471`); V-JEPA 2 (`arXiv:2506.09985`).

### Energy-Based Latent Planning (MPC) (`feedback_or_delay`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Optimizing action sequences by minimizing latent distance to a goal image enables zero-shot control.
- **What happens:** A planner searches candidate action sequences inside the latent predictor to match a target goal embedding.
- **Why it works:** No hand-written dense reward function is needed once a goal image is given.
- **Why it breaks (`feedback_or_delay`):** Local minima in latent space can trap gradient planners around physical obstacles.
- **How to prove it wrong:** Compare goal-reach rate on occluded tabletop manipulation with single-step versus 15-step latent MPC.
- **Verified source:** V-JEPA 2 (`arXiv:2506.09985`).

### Representational Collapse & Target EMA Stabilization (`incentive_or_proxy_gap`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Exponential Moving Average (EMA) target encoders stop joint-embedding networks from collapsing to trivial constants.
- **What happens:** The predictor matches a slowly moving copy of the encoder rather than a jointly updated output.
- **Why it works:** Asymmetric target lag forces features to stay informative about real scene changes.
- **Why it breaks (`incentive_or_proxy_gap`):** Bad EMA decay rates either freeze learning or allow slow feature drift.
- **How to prove it wrong:** Remove target EMA stop-gradient and log latent feature variance over 500 steps.
- **Verified source:** Assran et al. / V-JEPA (`arXiv:2404.08471`).

### Hierarchical Multi-Timescale World Abstraction (`waiting_or_movement`)
- **Horizon:** Emerging (2027-2029)
- **Subtrend:** Fast low-level dynamics handle millisecond contacts while slow high-level states plan multi-minute goals.
- **What happens:** Stacked predictors operate at different clock rates so long-horizon plans do not roll out frame by frame.
- **Why it works:** Coarse temporal jumps cut compounding rollout error over long tasks.
- **Why it breaks (`waiting_or_movement`):** Misaligned boundaries between fast and slow clocks cause brittle subgoal handoffs.
- **How to prove it wrong:** Compare 60-second navigation drift between 30-Hz frame rollouts and 2-level hierarchical rollouts.
- **Verified source:** UPenn CIS 6280 World Models Syllabus.

## Theme 2: Interactive Action-Conditioned Video Simulators (Genie & Cosmos)
*Diffusion and autoregressive video transformers turn prompts and key presses into playable 3D worlds.*

### Genie: Unsupervised Latent Action Discovery (`information`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Learning discrete latent actions directly from unlabeled internet videos creates playable worlds without action labels.
- **What happens:** A latent action model infers what changed between consecutive frames, letting users steer generated worlds.
- **Why it works:** Unlocks trillions of unlabeled video frames instead of tiny teleoperated robot datasets.
- **Why it breaks (`information`):** Latent action tokens can entangle camera motion with object movement.
- **How to prove it wrong:** Test whether holding one latent action token constant produces consistent motion across unseen rooms.
- **Verified source:** Genie (`arXiv:2402.15391`).

### NVIDIA Cosmos World Foundation Models (`boundary_constraint`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Pre-trained physical-AI video tokenizers and diffusion models generate synthetic driving and robot training rollouts.
- **What happens:** Cosmos trains autoregressive and diffusion world models on curated physical video plus 3D-consistent guardrails.
- **Why it works:** Generates rare edge-case crash and manipulation scenarios safely without risking real hardware.
- **Why it breaks (`boundary_constraint`):** Generated physics can still violate conservation of momentum or pass solid objects through walls.
- **How to prove it wrong:** Audit contact penetration and gravity acceleration across 100 generated robot-grasp videos.
- **Verified source:** NVIDIA Cosmos (`arXiv:2501.03575`).

### DIAMOND & GameNGen Real-Time Diffusion Engines (`feedback_or_delay`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Few-step diffusion models simulate interactive Atari and 3D shooter frames at 20+ frames per second.
- **What happens:** Noise-augmented conditioning trains diffusion models to stay stable under their own autoregressive frame errors.
- **Why it works:** Preserving crisp visual detail captures tiny game bullets and objects that blurry VAEs erase.
- **Why it breaks (`feedback_or_delay`):** Long-term object permanence fades once an item leaves the short context window.
- **How to prove it wrong:** Turn the camera 360 degrees away from an object and measure whether the object remains unchanged on return.
- **Verified source:** DIAMOND (`arXiv:2405.12399`); GameNGen (`arXiv:2408.14837`).

### 3D Spatial Memory & Persistent Scene Graphs (`waiting_or_movement`)
- **Horizon:** Emerging (2027-2029)
- **Subtrend:** Coupling video generators with explicit 3D Gaussian or voxel memory fixes off-screen forgetting.
- **What happens:** A persistent 3D spatial cache stores observed geometry so revisiting a room restores exact walls and objects.
- **Why it works:** Explicit geometric memory removes the short context-window limit of pure video transformers.
- **Why it breaks (`waiting_or_movement`):** Updating 3D caches when objects move dynamically requires fast segmentation and tracking.
- **How to prove it wrong:** Measure geometric consistency error after a 50-meter loop return in a generated 3D building.
- **Verified source:** UPenn CIS 6280 & 2026 Spatial World Models.

## Theme 3: Model-Based RL, DreamerV3 & Imagination Rollouts
*Training policies inside learned latent dynamics cuts real-world environment interactions by orders of magnitude.*

### DreamerV3 Recurrent State-Space Models (RSSM) (`sample_support`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Combining deterministic memory with stochastic latent jumps masters diverse domains with one fixed hyperparameter set.
- **What happens:** DreamerV3 learns a compact latent world model and trains an actor-critic purely on imagined rollouts.
- **Why it works:** Symlog reward scaling and KL balancing stabilize training across wildly different reward magnitudes.
- **Why it breaks (`sample_support`):** Imagination horizons stay short (~15 steps) before latent drift degrades policy gradients.
- **How to prove it wrong:** Compare real-environment sample efficiency of DreamerV3 versus model-free PPO on sparse-reward tasks.
- **Verified source:** DreamerV3 (`arXiv:2301.04104`).

### UniSim: Unified Real-World Interactive Simulation (`sample_support`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Fusing navigation, manipulation, and human video datasets builds one general action-conditioned simulator.
- **What happens:** UniSim conditions video prediction on text commands, low-level motor controls, and camera motion.
- **Why it works:** Enables offline evaluation of high-level vision-language planners before physical robot trials.
- **Why it breaks (`sample_support`):** Domain mismatch between internet video and robot camera angles degrades policy transfer.
- **How to prove it wrong:** Compare simulated success rate in UniSim against physical robot trials on 20 tabletop tasks.
- **Verified source:** UniSim (`arXiv:2310.06114`).

### GAIA-1 & Autonomous Driving World Models (`boundary_constraint`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Multimodal driving world models forecast multi-agent traffic scenes conditioned on steering and text.
- **What happens:** GAIA-1 tokenizes video, vehicle telemetry, and scene text to imagine plausible future traffic evolutions.
- **Why it works:** Lets autonomous-vehicle teams stress-test rare cut-in and pedestrian hazards off-road.
- **Why it breaks (`boundary_constraint`):** Rare physical failure modes remain under-represented in normal highway training logs.
- **How to prove it wrong:** Measure collision-rate calibration between GAIA-1 rollouts and real closed-course tests.
- **Verified source:** GAIA-1 (`arXiv:2309.17080`).

### Compounding Rollout Error & Uncertainty-Aware Horizon Truncation (`feedback_or_delay`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Stopping imagined rollouts as soon as ensemble disagreement spikes prevents policies from exploiting model hallucinations.
- **What happens:** An ensemble of dynamics models tracks prediction variance and halts rollout when uncertainty crosses a threshold.
- **Why it works:** Prevents RL actors from farming imaginary reward bugs inside broken physics regions.
- **Why it breaks (`feedback_or_delay`):** Overly conservative truncation limits lookahead on tasks requiring long multi-step planning.
- **How to prove it wrong:** Compare policy return under fixed 30-step rollouts versus uncertainty-truncated rollouts.
- **Verified source:** Ha & Schmidhuber (`arXiv:1803.10122`); Lab 01/02.

## Theme 4: Physical Consistency, Sim-to-Real Verification & Governance
*Turning impressive video demos into trustworthy engineering simulators requires hard physics checks.*

### Physics Violation Auditing (Gravity, Contact & Conservation) (`incentive_or_proxy_gap`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Visual realism scores (FVD) miss impossible physics; explicit mechanical verifiers must score world models.
- **What happens:** Automated physics checkers measure gravity acceleration, solid interpenetration, and momentum conservation on generated clips.
- **Why it works:** Exposes models that look photorealistic while failing basic Newtonian mechanics.
- **Why it breaks (`incentive_or_proxy_gap`):** Estimating exact 3D mass and friction from monocular RGB video remains noisy.
- **How to prove it wrong:** Score 100 generated drops and collisions on both FVD visual quality and Newtonian gravity error.
- **Verified source:** UPenn CIS 6280 & 2026 Physical AI Audits.

### Hybrid Neural-Physics Simulators (MuJoCo + Neural Rendering) (`boundary_constraint`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Using exact rigid-body physics engines for contacts and neural models for lighting combines speed and truth.
- **What happens:** A deterministic engine computes collisions and forces while a neural renderer adds realistic textures and clutter.
- **Why it works:** Eliminates object teleportation and contact penetration during delicate robot grasping.
- **Why it breaks (`boundary_constraint`):** Deformable cloth, fluids, and soft tissues still challenge rigid-body physics engines.
- **How to prove it wrong:** Compare real-robot grasp transfer trained on pure video world models versus hybrid physics-neural renders.
- **Verified source:** Cosmos (`arXiv:2501.03575`) & MuJoCo Sim2Real.

### Real-Time Inference Latency & Distilled World Models (`waiting_or_movement`)
- **Horizon:** Active Now (2025-2026)
- **Subtrend:** Closing a 30-Hz control loop requires 1-step to 4-step distilled world models rather than 50-step diffusion.
- **What happens:** Consistency distillation and KV-cached autoregressive streaming slash per-frame latency under 35 milliseconds.
- **Why it works:** Enables live interactive teleoperation and closed-loop MPC planning on edge GPUs.
- **Why it breaks (`waiting_or_movement`):** Aggressive step distillation degrades fine contact clarity and long-horizon stability.
- **How to prove it wrong:** Measure frames-per-second and 10-second drift error across 50-step, 4-step, and 1-step world models.
- **Verified source:** GameNGen (`arXiv:2408.14837`); FastGen-Causal.

### Synthetic Data Loops & Real-World Calibration Anchors (`sample_support`)
- **Horizon:** Emerging (2027-2029)
- **Subtrend:** Pure synthetic self-training amplifies physics bias unless anchored continuously by real sensor logs.
- **What happens:** Teams mix verified real-world robot and sensor trajectories into every synthetic training batch.
- **Why it works:** Keeps world-model distributions locked to real friction, lighting, and wear over time.
- **Why it breaks (`sample_support`):** Collecting fresh real-world failure trajectories remains the slowest operational bottleneck.
- **How to prove it wrong:** Track real-world task success across 5 generations of pure synthetic versus 20%-real-anchored training.
- **Verified source:** UPenn CIS 6280 & Physical AI Frontier.
