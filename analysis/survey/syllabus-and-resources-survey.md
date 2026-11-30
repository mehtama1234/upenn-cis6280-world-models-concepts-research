# UPenn CIS 6280 (Fall 2026) — Themes, Subthemes & Syllabus Resources Survey

> **Provenance & Review Gate**
> - **Status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)
> - **Primary Sources:** `raw-material/course-homepage.html` (`sha256: dd6b743f062cc1bf70290d96ce4928bfa94786d3b871c95e114eefb94c756d74`), `raw-material/resources/manifest.json`, and 29 fetched resource texts in `raw-material/resources/fetched/*.txt`
> - **Structured Companion:** `analysis/survey/taxonomy.json`
> - **Inspection Honesty:** 28 of 35 external resources were inspected directly from fetched HTML/PDF text (`complete_source_read` or `selected_sections_read`). Seven items—five `video_or_gated` talks, Richard Sutton's PDF (`error:URLError`), and Yann LeCun's OpenReview URL (which returned a 288-byte browser verification gate)—are explicitly tracked as `metadata_only` with zero invented claims.

---

## 1. Plain-Language Orientation: What Problem Does This Course Actually Study?

Imagine trying to catch a glass slipping off a kitchen counter. You do not wait for the glass to shatter on the floor before moving your hand. Before your muscles even finish reacting, your brain runs a quick mental rehearsal: *where is the glass now, how fast is it tipping, and where will it be half a second later if I reach left?*

A **world model** is a machine's version of that mental rehearsal. Given what it can sense right now and an action it might take, it predicts how the world will change next.

The puzzle at the center of **UPenn CIS 6280 (World Models, Fall 2026, Jiatao Gu)** is why the phrase "world model" now means so many incompatible things at once. A video generator that draws realistic flames, a 3D engine that builds a walkable room, a compact state tracker for a robot arm, and a language model writing simulation code are all called world models. As the course homepage stresses, *representation, prediction, and interaction are recurring questions, not separate phases*. Every system in the syllabus makes a specific bet on:
1. **What hidden state to keep** (pixels, compressed latents, 3D geometry, or text/code),
2. **How to roll that state forward** under actions without drifting into fantasy, and
3. **How to connect imagined futures back to real decisions**—and prove the model actually helps.

---

## 2. The 5-Theme × 18-Subtheme Architecture of CIS 6280

The 19 scheduled lectures, 2 special-topic sessions on normalizing flows, and the TBD capstone topic (*Evaluating World Models: Utility, Robustness, and Open Problems*) organize cleanly into **5 themes** and **18 subthemes**, triangulated across **Academia**, **Industrial Labs**, and **Industry**.

### Theme 1: Foundations, Probabilistic Formulations & State-Space Inference (`L1–L4`)
*Plain question:* How does an agent infer what is really happening in the world when it only sees noisy, partial snapshots?
*Primary limits:* `information`, `feedback_or_delay`

- **Academia Signal:** Grounds world models in the partially observable Markov decision process (POMDP) and state-space tradition: hidden state vs. partial observation, transition and emission distributions, Kalman filtering/smoothing, and Solomonoff-style induction linking compression and prediction to causal structure.
- **Industrial Lab Signal:** Separates overloaded "world model" claims into three functional projections of the POMDP loop—**Renderers** (pixels), **Simulators** (state), and **Planners** (actions)—while showing that one-step open-loop accuracy masks closed-loop rollout drift.
- **Industry Signal:** Production autonomy and control stacks still depend on explicit state estimation, deterministic reset/step contracts, and closed-loop validation harnesses (such as Wayve's Simulation 2.0) rather than open-loop video replay.
- **Gap Diagnosis:** Classical linear-Gaussian state-space models give exact belief updates and observability guarantees only under known, low-dimensional dynamics, while neural predictors handle raw sensor streams without calibrated uncertainty or drift guarantees.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 1 | POMDP Loop & Functional Taxonomy (Renderers, Simulators, Planners) | L1, L2 | `information` | No single architecture simultaneously delivers visual fidelity, exact physical state simulation, and reliable action planning. |
| 2 | Trajectory Distributions, One-Step vs. Rollout Objectives & Compounding Error | L2, L3 | `feedback_or_delay` | Models trained on ground-truth prefixes accumulate errors once fed their own predictions in closed-loop rollouts. |
| 3 | Environment Interfaces, Reset/Step Contracts & Closed-Loop Rollout Harnesses | L3 | `boundary_constraint` | Standard RL APIs assume clean resettable transitions, whereas real robots and living cells require persistent stateful harnesses. |
| 4 | Linear-Gaussian State-Space Models, Filtering, Smoothing & Observability | L4 | `information` | Extending exact Bayesian belief tracking from low-dimensional sensors to high-dimensional pixel and tactile streams. |

---

### Theme 2: Self-Supervised Representations, Latent Dynamics & Model-Based Control (`L5–L10`)
*Plain question:* What should a world model keep and what should it discard so it can plan in imagination without wasting capacity on unpredictable pixel noise?
*Primary limits:* `information`, `sample_support`, `incentive_or_proxy_gap`

- **Academia Signal:** Contrasts pixel-reconstruction models (VAEs, World Models 2018) against non-reconstructive latent prediction (contrastive InfoNCE, BYOL, I-JEPA, V-JEPA, DINO-WM), and formalizes latent belief rollouts (RSSM) for planning (CEM/MPPI) and actor-critic learning in imagination (Dreamer).
- **Industrial Lab Signal:** Meta AI's **V-JEPA 2** and NYU's **DINO-WM** show that predicting in self-supervised visual feature spaces enables zero-shot goal-image robot planning without pixel decoders or reward functions, while DeepMind's **DreamerV3** solves 150+ tasks—including collecting diamonds in Minecraft from scratch—with a single normalized configuration.
- **Industry Signal:** Compact latent models pay off when real-world interaction is expensive (**DayDreamer** learns quadruped walking in 1 hour of physical experience), yet optimizers still exploit flaws in imperfect learned models to find hallucinated high-reward shortcuts.
- **Gap Diagnosis:** Dropping pixel reconstruction avoids wasting capacity on stochastic textures, but latent-only spaces risk representation collapse or dropping fine contact geometry needed for dexterous manipulation.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 5 | Contrastive, Masked & Autoregressive Feature Learning and Linear Probing | L5 | `information` | High static linear-probe accuracy does not guarantee that dynamics remain predictable or controllable in that feature space. |
| 6 | Joint-Embedding Predictive Architectures (I-JEPA, V-JEPA 2, DINO-WM, LeWM) | L6, L10 | `information` | Preventing representation collapse while handling multimodal, stochastic futures in latent space without brittle regularizers. |
| 7 | VAEs, ELBO, Posterior Collapse, World Models (2018) & RSSM | L7, L8, L10 | `information` | Tight KL bottlenecks cause posterior collapse and erase small task-critical objects; loose bottlenecks memorize background clutter. |
| 8 | MPC, CEM, MPPI, Dreamer / DreamerV3 & Imagination-Augmented Planning | L9, L10, L11 | `sample_support` | Planners and policies exploit learned-model errors over long horizons, producing imagined plans that fail in reality. |

---

### Theme 3: Generative Video World Models, Fast Sampling & Interactive Rollouts (`L11–L14`, `ST15–16`)
*Plain question:* How can a slow video generator become a real-time, action-responsive simulator that stays coherent beyond a few seconds?
*Primary limits:* `waiting_or_movement`, `feedback_or_delay`

- **Academia Signal:** Bridges VAEs to diffusion, DDIM, flow matching, and invertible normalizing flows (Special Topics 15–16); addresses autoregressive drift through diffusion forcing, Self Forcing, Causal Forcing, and Self-Forcing++, and compresses sampling steps via flow maps, BOOT, pi-Flow, consistency models, MeanFlow, DMD, Drifting, and FD-Loss.
- **Industrial Lab Signal:** Interactive video simulators such as Google DeepMind's **Genie** (up to Genie 4) and Wayve's **GAIA-4** shift video models from passive clip synthesis to live action- and language-conditioned closed-loop rollouts.
- **Industry Signal:** Interactive gaming and closed-loop robotics impose hard wall-clock latency budgets (e.g., 7 Hz control in DreamZero), requiring aggressive few-step distillation and causal attention while video renderers still struggle with physical exactness.
- **Gap Diagnosis:** Internet video gives renderers vast data coverage, but 2D frame-by-frame generation lacks persistent 3D state and conservation laws, causing scenes to drift or violate physics under novel user actions.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 9 | Diffusion, DDIM, Flow Matching & Normalizing Flows as World Backbones | L11, L12, ST15–16 | `waiting_or_movement` | Iterative ODE/SDE denoising trades sample quality against latency; exact-likelihood normalizing flows face expressivity limits at video scale. |
| 10 | U-Net vs. DiT, Spatial-Temporal Attention & Latent Video Generation | L12, L13 | `waiting_or_movement` | Quadratic attention cost over long horizons caps memory length, causing models to forget objects once they leave the short context window. |
| 11 | Teacher Forcing, Diffusion Forcing, Self Forcing & Causal Rollout Stability | L13, L14 | `feedback_or_delay` | Aligning training noise schedules with autoregressive inference so long interactive rollouts neither freeze nor dissolve into artifacts. |
| 12 | Flow Maps, Consistency, MeanFlow, Distribution Matching & Interactive Simulators | L13, L14 | `waiting_or_movement` | Distilling many-step video diffusion into 1–4 steps for real-time interaction without losing action responsiveness or physical coherence. |

---

### Theme 4: Spatial, 3D/4D & Multi-Scale Physical World Models (`L15–L16`)
*Plain question:* Why do 2D video frames break down when you move around a corner, and what 3D/4D structures keep geometry and physics consistent over time?
*Primary limits:* `boundary_constraint`, `sample_support`

- **Academia Signal:** Compares explicit and implicit 3D/4D structures—point clouds, meshes, voxels, neural fields, NeRFs, 3D Gaussian splats, pointmaps, and persistent 4D point trajectories—culminating in PointWorld training and planning.
- **Industrial Lab Signal:** Fei-Fei Li and World Labs argue that **simulation is the linchpin** between rendering and planning: **Marble** generates persistent 3D worlds exporting both Gaussian splats (for viewing) and collision meshes (for physics engines), while GenBio AI's **AIDO Cell** extends persistent multi-scale world state to whole-cell biology.
- **Industry Signal:** Digital twins, VFX, robotics training, autonomous driving, and drug discovery demand geometrically exact, editable, physics-compatible state, yet annotated 3D and multi-physics data are orders of magnitude scarcer than 2D video.
- **Gap Diagnosis:** Generative 3D assets often look plausible while hiding self-intersections, wrong scale, or missing friction/mass properties that break physics engines on contact.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 13 | Points, Meshes, Voxels, NeRF, Gaussian Splats & Persistent 4D Point Trajectories | L15 | `boundary_constraint` | Finding a representation that is both differentiable for learning and structurally valid (watertight, collision-safe, material-aware) for physics. |
| 14 | Pointmaps, Native vs. Video-Based 3D Generation, Marble & PointWorld | L16 | `sample_support` | Severe scarcity of 3D/4D datasets with explicit geometry, material properties, and contact annotations compared to internet RGB video. |
| 15 | Multi-Scale Scientific & Closed-Loop Physical Simulators (Cell Biology & Driving) | L15, L16 | `boundary_constraint` | Propagating interventions coherently across coupled scales (molecular-to-cellular or ego-to-reactive-traffic) without violating causal constraints. |

---

### Theme 5: Robotics, World-Action Models, LLM Agents & Evaluation (`L17–L19`, `TBD`)
*Plain question:* How do we turn imagined futures into reliable physical actions and symbolic reasoning—and how do we prove a world model actually helps?
*Primary limits:* `incentive_or_proxy_gap`, `sample_support`, `feedback_or_delay`

- **Academia Signal:** Traces robot control from classical physics MPC (MIT Cheetah 3) and sensorimotor self-supervision (Malik) through sim-to-real domain randomization, Vision-Language-Action policies (**OpenVLA**), coupled World-Action Models (Zhang et al., **DreamZero**), and language/code as executable world models.
- **Industrial Lab Signal:** **DreamZero** demonstrates that jointly predicting video and actions on a 14B autoregressive video diffusion backbone runs at 7 Hz closed-loop, delivers over 2× generalization over VLAs on unseen physical tasks, gains over 42% on unseen tasks from 10–20 minutes of video-only demos, and adapts to a new robot (YAM) with 30 minutes of play data.
- **Industry Signal:** Real-world robot demos remain mostly limited to constrained lab setups and short horizons; production deployment faces robot-data scarcity, contact sim-to-real gaps, and no agreed utility-based evaluation standard.
- **Gap Diagnosis:** Visual quality and open-loop prediction loss are weak proxies for closed-loop decision utility; a model that renders sharper pixels can still plan worse than a compact task-relevant dynamics model.

| # | Subtheme | Lectures | Dominant Limit | Core Open Problem |
|---|---|---|---|---|
| 16 | Proprioception, Touch, Classical MPC, DayDreamer & Sim-to-Real Transfer | L17 | `sample_support` | Closing contact-rich sim-to-real gaps without hazardous hardware trial-and-error or brittle domain randomization. |
| 17 | Vision-Language-Action Policies (OpenVLA) vs. World-Action Models (DreamZero) | L18 | `feedback_or_delay` | VLAs struggle with unseen physical motions; WAMs add dense video prediction but face strict real-time latency constraints. |
| 18 | LLMs & Code as Executable World Models, Agentic RL & World Model Evaluation | L19, TBD | `incentive_or_proxy_gap` | Proving that a world model improves downstream control, counterfactual safety, and OOD generalization rather than proxy pixel/token metrics. |

---

## 3. Deep Synthesis of the 4 Syllabus Resource Shelves + Lecture Readings

### Shelf 01: Essays & Perspectives — Five Competing Bets on What a World Model Should Be

Comparing the inspected essays reveals a sharp structural debate over **what output a world model should produce** and **where its abstraction boundary should sit**:

1. **World Labs — *A Functional Taxonomy of World Models* (`complete_source_read`):** Cuts through terminology confusion by projecting every system onto the classical POMDP loop (*agent → action → state → observation*):
   - **Renderers** output *observations/pixels* (e.g., Genie 3, RTFM). Commercially mature, trained on abundant internet video, but optimize visual plausibility rather than physical accuracy.
   - **Simulators** output *state* (geometry, physics, dynamics; e.g., Marble exporting Gaussian splats + collision meshes). Least hyped yet the structural linchpin from which both pixels and action consequences can be derived.
   - **Planners** output *actions* (e.g., VLAs, model-based planners, World-Action Models). Most nascent; demos remain confined to short-horizon lab setups.
   - *Thesis:* The three categories are converging into unified world models, but reconciling abundant 2D video data with scarce 3D/robot data inside one architecture is the defining open problem.

2. **Fei-Fei Li — *From Words to Worlds* (`complete_source_read`):** Diagnoses LLMs as *"wordsmiths in the dark"*—fluent in text yet rarely better than chance on distance, orientation, mental rotation, or multi-second physical coherence. Defines spatially intelligent world models via three required capabilities (**Generative**, **Multimodal**, **Interactive**) and names three concrete bottlenecks: a universal spatial training objective, extracting 3D signal from RGB + synthetic + tactile data, and 3D/4D-aware architectures beyond 1D/2D tokenization (citing RTFM's spatially grounded frames and Marble).

3. **Ha & Schmidhuber — *World Models* (2018, `selected_sections_read`):** The canonical latent-space blueprint—splitting the agent into a visual encoder (**V**, VAE), a temporal dynamics predictor (**M**, MDN-RNN), and a tiny linear controller (**C**). Its signature result is training the controller *entirely inside the model's hallucinated dream* and transferring it back to the real environment—highlighting both the sample-saving power of imagination and the risk of policy exploitation of dream flaws.

4. **Yann LeCun's JEPA Blueprint (*OpenReview URL: `metadata_only` due to browser verification gate; inspected via Rohit Bandaru's `Deep Dive into Yann LeCun's JEPA` lecture reading*):** Directly opposes generative pixel prediction. Instead of predicting every stochastic pixel (which wastes capacity on unpredictable background details), **JEPA** predicts *abstract target embeddings* in latent space using energy-based models, stop-gradient target encoders, and hierarchical abstraction (**H-JEPA**), paired with a modular Actor, Cost, Configurator, and World Model.

5. **Google DeepMind — *Agents That Imagine and Plan* (`complete_source_read`):** Addresses the central flaw of naive planning—*what if the world model is imperfect?* **Imagination-Augmented Agents (I2A)** add an imagination encoder that extracts useful clues from imperfect rollouts beyond scalar rewards, plus a learned manager that decides *how many* imagination steps to run or *which* model (cheap vs. accurate) to query—outperforming fixed search on irreversible Sokoban puzzles and nonlinear spaceship control.

*(Note: Richard Sutton's **The Quest for a Common Model of the Intelligent Decision Maker** failed automated fetch with `error:URLError` and is cataloged as `metadata_only`.)*

---

### Shelf 02: Tutorials & Collections — Mapping the Field's Vocabulary and Design Axes

Across the six inspected tutorials, workshops, and slide decks, four unifying frameworks stand out:

- **CVPR 2025 Tutorial (*From Video Generation to World Model*):** Traces the bridge from text-to-video diffusion (Sora, Kling, Genie, MovieGen) to controllable, physics-grounded interactive simulators—highlighting Jack Parker-Holder's framing of foundation world models trained on passive internet video as generators of open-ended training curricula for embodied agents.
- **Mila 2026 Workshop (*World Modeling Workshop*):** Explicitly convened to break silos between five communities working on the same problem with incompatible vocabularies: self-supervised learning, generative modeling, RL, robotics, and LLMs.
- **Dong et al. (*Awesome World Models*):** Classifies the literature into **four formal branches**—(1) RL-based, (2) observation-level generative (language, visual, 3D/4D), (3) latent-space, and (4) object-centric—and tracks benchmarks and physics engines across robotics, driving, science, games, and GUI agents.
- **Zhang et al. (*From World Models to World Action Models*):** Separates world models into **observation-space** vs. **state-space** predictors, then organizes **World Action Models (WAMs)** by how tightly future prediction couples to action generation: **explicit**, **latent**, **joint**, or **auxiliary**.
- **CMU 10-x23 (*Gormley & Nayebi*) & Stanford CS234 (*Shane Gu, 2026*):** CMU anchors world models in $s' \sim p(s' \mid s, a)$ and six concrete use cases (robotics data, driving data, prompted games, 3D graphics, physical hypothesis testing, VR/AR). Stanford CS234 adds Jitendra Malik's cautionary critique (control theorists called these "dynamics models" since 1960), connects prediction to Solomonoff induction and causal OOD generalization, introduces **three levels of predictability maximization** (Level 1: passive fit; Level 2: active exploration/DAgger/curiosity; Level 3: acting on the world to make the world fit one's model—still unsolved at scale), and contrasts **shooting** vs. **direct collocation** (Contact Invariant Optimization: *"first solve task, then fix physics"*).

---

### Shelf 03: Talks & Seminars — Sensorimotor Grounding & Metadata-Only Inventory

- **Inspected (`complete_source_read`):** **Jitendra Malik (*The Sensorimotor Road to Artificial Intelligence*, UC Berkeley 2023)** grounds intelligence in Cambrian-era mobile animals and Gibson's loop (*"we see in order to move and we move in order to see"*). Instead of labeling images offline, Malik's legged robot trains its vision system in the wild by using its own proprioceptive joint angles to predict what leg depth will be **1.5 seconds later** on stairs and rough terrain—turning embodiment itself into a self-supervised dynamics signal.
- **Metadata-Only (`video_or_gated`, 0 chars fetched):** Five seminar/talk links on the syllabus are video/gated portals and are recorded without unverified claims:
  1. *Fireside Chat with Ilya Sutskever and Jensen Huang* (NVIDIA GTC 2023)
  2. *With Spatial Intelligence, AI Will Understand the Real World* (Fei-Fei Li, TED 2024)
  3. *Fireside Chat with Yann LeCun* (RAISE 2026)
  4. *A Path Towards Autonomous Machine Intelligence* (Yann LeCun, AFOSR 2024)
  5. *A Path Towards Autonomous Machine Intelligence* (Yann LeCun, IHES 2023)

---

### Shelf 04 & Lecture Readings: Systems & Demos Comparative Matrix

The table below synthesizes all **8 Systems & Demos** alongside the two **Lecture 18 Robotics Readings** (`OpenVLA` and `DreamZero`) strictly from their inspected fetched texts:

| System | Functional Role (World Labs Lens) | State / Representation Space | Action / Control Interface | Verified Core Capability (From Fetched Text) | Primary Limit Addressed |
|---|---|---|---|---|---|
| **DreamerV3** (Hafner et al.) | Latent Simulator + Planner | Learned latent RSSM with normalization & balancing | Discrete & continuous RL actions (actor-critic in imagination) | Outperforms specialized methods across 150+ tasks with one configuration; first algorithm to collect diamonds in Minecraft from scratch without human data or curricula. | `sample_support` |
| **DayDreamer** (Wu et al.) | Latent Simulator + Planner | Dreamer latent world model trained directly online | Physical robot joint/arm/wheel actions (no external simulator) | Trains a real quadruped to roll over, stand, and walk in 1 hour (adapts to pushes in 10 min), two arms to pick-and-place from cameras + sparse rewards, and a wheeled robot to navigate from pixels. | `sample_support` |
| **V-JEPA 2** (Meta AI) | Latent Predictive World Model + Planner | Self-supervised video joint-embedding latent space (no pixel decoder) | Goal-image conditioned zero-shot planning after fine-tuning on 62h Droid robot data | Motion understanding, action anticipation, and zero-shot robot arm reaching, grasping, and pick-and-place on unfamiliar objects in new environments. | `information` |
| **DINO-WM** (Zhou et al., ICML 2025) | Latent Predictive World Model + Planner | Frozen DINOv2 spatial patch features (no pixel reconstruction) | Test-time action sequence optimization toward goal patch features | Trained purely on offline trajectories without reward models or inverse models; zero-shot planning across 6 maze, push-manipulation, and multi-particle environments. | `information` |
| **Genie** (Google DeepMind, page shows Genie 4) | Interactive Renderer / Video World Model | Multimodal generative video world model backed by Gemini Omni & Gemini reasoning | Live natural-language edits, camera movement, adding characters, weather changes | Real-time generation and interactive exploration/editing of 3D-like worlds with continuity from text and live user inputs. | `waiting_or_movement` |
| **Marble** (World Labs) | Renderer + 3D Simulator | Persistent 3D environments (Gaussian splats + collision meshes) | Multimodal prompts (text, image, video, coarse 3D layout) + interactive editing/expansion | Generates and edits persistent 3D worlds exportable as Gaussian splats, meshes, or videos for gaming, VFX, design, and robotics. | `boundary_constraint` |
| **GAIA-4** (Wayve) | Closed-Loop Driving Simulator | Raw recorded sensor-data world model (no HD maps or hand-built scene graphs) | Closed-loop AI Driver steering/braking under a "world-on-rails" constraint | Generates counterfactual driving futures where ego actions change sensor inputs while other road users replay logged behavior for conservative safety validation (Simulation 2.0). | `feedback_or_delay` |
| **AIDO Cell Simulator** (GenBio AI) | Multi-Scale Scientific Simulator | Unified persistent whole-cell latent state + stateful world-model harness | Sequential biological experimental interventions & on-demand assay queries | Decodes coherent multimodal readouts (chromatin, histone marks, expression, protein structure, morphology) from one shared state across DNA-to-cell scales. | `boundary_constraint` |
| **OpenVLA** (L18 Reading) | Planner (VLA Policy) | 7B Vision-Language-Action model (no explicit future-world generator) | Direct robot manipulation actions pretrained on 970k Open X-Embodiment episodes | Open-source generalist multi-robot manipulation policy with parameter-efficient fine-tuning for new robot setups. | `sample_support` |
| **DreamZero** (L18 Reading) | Joint World-Action Model (Renderer + Planner) | 14B autoregressive video diffusion backbone jointly modeling video and actions | 7 Hz real-time closed-loop robot control | >2× generalization over VLAs on unseen physical tasks; >42% gain on unseen tasks from 10–20 min of video-only demos; adapts to a new robot (YAM) with 30 min of play data. | `feedback_or_delay` |

*(Foundational Lecture Readings L2–L7—Samani's MBRL History, Gymnasium Basic Usage, Dynamax Kalman Filter Tracking, Lilian Weng's Contrastive Learning & Autoencoder-to-Beta-VAE, Rohit Bandaru's JEPA Deep Dive, and Carl Doersch's VAE Tutorial—provide the mathematical and software scaffolding for Themes 1 and 2.)*

---

## 4. Fundamental-Limit Matrix & Open Problems

Every subtheme in CIS 6280 bottoms out in one of the **6 fundamental limits**:

| Fundamental Limit | Subthemes Governed (#) | Core Physical / Mathematical Bottleneck in World Models |
|---|---|---|
| **`information`** | 1, 4, 5, 6, 7 (5 subthemes) | Hidden world state is never directly observed; models must infer unobserved variables (velocity, mass, occlusion) while filtering out unpredictable pixel noise without collapsing task-relevant details. |
| **`waiting_or_movement`** | 9, 10, 12 (3 subthemes) | Iterative denoising (diffusion/flow matching) and quadratic spatiotemporal attention create hard compute/latency walls against real-time 7–30 Hz interactive simulation and long-horizon memory. |
| **`feedback_or_delay`** | 2, 11, 17 (3 subthemes) | Closed-loop rollouts feed a model's own errors back as future inputs, turning tiny one-step prediction errors into runaway drift (exposure bias) once actions shift the distribution. |
| **`sample_support`** | 8, 14, 16 (3 subthemes) | 3D annotated physics assets and physical robot demonstrations are orders of magnitude scarcer than internet text/video; planners and policies quickly wander outside the data support and exploit model errors. |
| **`boundary_constraint`** | 3, 13, 15 (3 subthemes) | Real physical and biological worlds obey hard geometric, contact, conservation, and multi-scale constraints—plus non-resettable state—that 2D pixel generators routinely violate. |
| **`incentive_or_proxy_gap`** | 18 (1 subtheme, cross-cutting) | Optimizing visual fidelity (FVD/LPIPS) or open-loop likelihood rewards pretty hallucinations rather than physical accuracy, counterfactual safety, or downstream decision utility. |

### Spotlight on the TBD Capstone Topic: *Evaluating World Models — Utility, Robustness, and Open Problems*

The course homepage highlights an unscheduled capstone topic—**Evaluating World Models: Utility, Robustness, and Open Problems**—that ties directly to the `incentive_or_proxy_gap` limit surfaced across the syllabus resources:

1. **Visual Plausibility ≠ Physical Utility:** As World Labs notes, a video renderer can produce a flawless aerial city shot that collapses the moment an agent tries to drive through it. Evaluation must separate *perceptual beauty* from *structural/physical validity* and *closed-loop control success*.
2. **Open-Loop Replay Hides Closed-Loop Failure:** As Wayve's GAIA-4 emphasizes, testing a policy on a fixed recording never tests what happens after the policy's own action changes the future. Utility evaluation requires **closed-loop counterfactual rollouts** (e.g., world-on-rails safety tests, zero-shot goal-image planning in V-JEPA 2 / DINO-WM, or unseen-motion tests in DreamZero).
3. **Robustness Against Model Exploitation & Distribution Shift:** Planners actively search for regions where the learned world model is wrong. Evaluating robustness requires testing out-of-distribution interventions, physical perturbations (like pushing DayDreamer's quadruped), and long-horizon memory persistence (remembering an occluded room or object minutes later).
4. **The Unresolved Grand Challenge:** Reconciling abundant 2D internet video with scarce 3D physical/robot data inside a single architecture that runs fast enough for real-time closed-loop control while preserving verifiable physical invariants.

---

## 5. Cross-Repository Bridges

CIS 6280 integrates directly with six sibling first-principles research repositories in this workspace:

| Sibling Repository | Connected CIS 6280 Lectures | Concrete Anchors | Conceptual Bridge |
|---|---|---|---|
| `stanford-aa203-optimal-learning-control-concepts-research` | L4, L9, L17 | `dynamic-programming.json`, `costate-adjoint-variable.json`, `behavioral-cloning.json` | Connects LGSSM planning, MPC/CEM/MPPI, gradient-based trajectory optimization, and VLA imitation to Bellman DP, Pontryagin adjoints, and compounding error. |
| `rl-first-principles` | L2, L3, L10, L11, L19 | `bellman-backup.json`, `exploration-and-coverage.json`, `llm-post-training.json` | Grounds Dreamer value learning, imagination rollouts, coverage bottlenecks, and L19 agentic RL in first-principles Bellman backups and proxy-reward dynamics. |
| `ammi-geometric-deep-learning-2022` | L5, L15, L16 | `geometric-priors-symmetry.json`, `geometric-message-passing.json`, `graphs-sets-message-passing.json` | Supplies symmetry, equivariance, and message-passing foundations for 3D/4D point clouds, meshes, coordinate frames, and multi-particle physics. |
| `stanford-cs329a-self-improving-ai-agents-concepts-research` | L9, L19, TBD | `test_time_compute.json`, `process_supervision.json`, `robust-verification-process-supervision.json` | Connects test-time planning/imagination, code as executable world models, and world-model evaluation to test-time compute scaling and verifier-grounded feedback. |
| `stanford-course-concepts-research` | L8, L12, L13, L18, L19 | `attention.json`, `cme295-transformer-self-attention.json`, `credit_assignment.json`, `cs224r-offline-rl.json` | Bridges DiT spatial-temporal attention, long-horizon credit assignment in imagination, and offline trajectory training (DINO-WM, OpenVLA). |
| `eigensteve-concepts-research` | L4, L9, L17 | `cb-001-overview.json`, `cb-003-stability-eigenvalues.json`, `cb-006-controllability-eigenvalue-placement.json`, `cb-007-controllability-impulse-response.json` | Anchors L4 state-space models, observability/controllability, Kalman filtering, and L17 classical robot MPC in linear dynamical systems and eigenvalue stability. |
