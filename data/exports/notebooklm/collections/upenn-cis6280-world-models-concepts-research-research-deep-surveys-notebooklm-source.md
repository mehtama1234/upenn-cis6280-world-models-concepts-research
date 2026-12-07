# upenn-cis6280-world-models-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 8

## Source: `research/deep-surveys/autoregressive-video-forcing-and-flow-maps.md`

# Deep Survey: Autoregressive Video Forcing, Fast Flow Maps & Normalizing Flows

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt` (61 slides)
> - `raw-material/extracted/lecture-12-video-diffusion-models.txt` (61 slides)
> - `raw-material/extracted/lecture-13-video-world-models-fast-sampling.txt` (68 slides)
> - `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt` (70 slides)
> - `raw-material/extracted/special-topic-normalizing-flows-world-models.txt` (90 slides)

## 1. Twin Bottlenecks of Interactive Video World Models
Turning a bidirectional video diffusion model (U-Net / DiT with full $O(T'^2 S^2)$ or factorized $O(T' S^2 + S T'^2)$ space-time attention, Lecture 12) into a live interactive world simulator hits two coupled walls:
1. **Exposure Bias & Compounding Drift (Feedback / Delay):** Training under Teacher Forcing always feeds spotless ground-truth past frames, leaving the generator uncalibrated to its own slightly flawed rollouts at inference time.
2. **Multi-Step Sampling Latency (Waiting / Movement):** Standard DDPM/flow ODE integration requires dozens of sequential neural evaluations per chunk, violating real-time interactive frame budgets.

## 2. Stabilizing Autoregressive Video Rollouts
Lectures 13 and 14 trace the progression from Teacher Forcing to stable long-horizon interactive rollouts:
- **Diffusion Forcing:** Assigns independent per-position noise levels during training so the model learns to denoise future frames conditioned on noisy, imperfect history.
- **Self Forcing:** Trains causally with a rolling KV cache on the model's own self-generated rollout prefixes and random denoising exits, supervising sequence realism via distribution-matching distillation (DMD/DMD2 reverse KL score difference $s_\phi - s_T$, Drifting batch local mean difference, and FD-Loss).
- **Causal Forcing & Self-Forcing++:** Causal Forcing corrects hidden future-noise averaging under bidirectional paired regression; Self-Forcing++ supervises random $K$-chunk windows drawn from much longer $L \gg K$ self-rollouts so stability extends beyond the teacher clip horizon.

## 3. Fast Few-Step Sampling & Exact-Likelihood Normalizing Flows
- **Trajectory-Based Distillation (Lecture 13):** Progressive Distillation, Reflow, Flow Maps $F_{s,t}$, BOOT, $\pi$-Flow, Consistency Models, and MeanFlow / iMF ($u = v + (t-s) du/ds$ via Jacobian-vector products) collapse 50-step ODE paths into 1–4 direct jumps.
- **Normalizing Flows as World Models (Special Topic, 90 slides):** Autoregressive Transformer flows (TARFlow, STARFlow FID `2.40`, STARFlow-V VBench `78.67/79.70`, STARFlow2) restore exact continuous log-likelihood via triangular Jacobians and noise-augmented Tweedie denoising. In NFWM, inverse-dynamics geometry shaping lifts Push-T success from `34%` to `86%` and achieves `0.97` 6-step collision readout on Flappy Bird (vs. `0.05–0.07` baselines).

## 4. What Evidence Does Not Establish
Local lecture slides verify fast-sampling distillation and Self-Forcing stability over extended clips, but note that 2D KV-cached video rollouts still lose 3D object permanence once scenes rotate out of the finite context window.

## Source: `research/deep-surveys/evaluating-world-models-and-systems-taxonomy.md`

# Deep Survey: Evaluating World Models & the 35-Resource Systems Taxonomy

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `analysis/survey/syllabus-and-resources-survey.md` & `analysis/survey/taxonomy.json`
> - `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
> - `raw-material/resources/fetched/from-words-to-worlds-fei-fei-li.txt`
> - `raw-material/resources/fetched/genie-google-deepmind.txt`, `marble-world-labs.txt`, `gaia-4-wayve.txt`, `aido-cell-simulator-genbio-ai.txt`, `daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`

## 1. World Labs Functional Taxonomy: Renderers vs. Simulators vs. Planners
Synthesizing the 35 syllabus resources exposes one central architectural fault line highlighted by World Labs' *A Functional Taxonomy of World Models*:
- **Renderers (e.g., Genie):** Leverage abundant 2D internet video to synthesize interactive visual rollouts, but lack persistent 3D state and physical conservation guarantees.
- **Persistent 3D / Multi-Scale Simulators (e.g., Marble, GAIA-4, AIDO Cell Simulator):** Maintain coherent spatial geometry, multi-agent driving counterfactuals (*world-on-rails* vs. reactive counterfactuals in GAIA-4), or multi-scale cellular perturbation dynamics (AIDO Cell), but face acute 3D/scientific data scarcity.
- **Planners & Latent Control Models (e.g., DreamerV3, DayDreamer, V-JEPA 2, DINO-WM):** Predict compact task-relevant state for fast decision-making on real hardware, but risk model exploitation and lack photorealistic visual auditability.

## 2. The TBD Capstone Problem: Why Visual Fidelity Lies
CIS 6280 explicitly reserves its capstone discussion for *"Evaluating World Models: Utility, Robustness, and Open Problems"*:
- **Visual-Quality Proxy Gap:** Standard video-generation scores (FID, aesthetic preference, open-loop replay) reward sharp textures even when objects shrink (violating mass conservation), vanish behind occluders, or ignore action switches.
- **Closed-Loop Decision Utility:** A world model is only as useful as the decisions it supports. Evaluating utility requires testing counterfactual interventions (what happens when the agent deviates from recorded logs?), multi-step rollout stability, physical conservation, and out-of-distribution robustness.

## 3. Cross-Domain Convergence Across the 8 Landmark Systems
Across the 8 systems featured on the CIS 6280 syllabus (*DreamerV3, V-JEPA 2, Genie, Marble, GAIA-4, AIDO Cell Simulator, DayDreamer, DINO-WM*), no single system solves all three axes simultaneously—visual realism, 3D/physical persistence, and millisecond closed-loop control—explaining why frontier research is converging toward hybrid 3D/latent/action-conditioned architectures.

## 4. What Evidence Does Not Establish
Our local resource catalog verifies 28 public web/PDF resources directly while honestly flagging 7 video/gated talks and blocked URLs as `metadata_only`; standardized cross-domain closed-loop benchmarks unifying video, 3D, robotics, and scientific simulators remain an open community problem.

## Source: `research/deep-surveys/foundations-simulators-and-belief-inference.md`

# Deep Survey: Foundations, Executable Simulators & State-Space Belief Inference

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-01-world-models-overview.txt` (63 slides)
> - `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt` (81 slides)
> - `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt` (64 slides)
> - `raw-material/extracted/lecture-04-state-space-models.txt` (56 slides)
> - `raw-material/extracted/lecture-04-lgssm-handwritten-notes.txt` (3 pages)

## 1. Why Agents Need an Internal Simulator (Lectures 1–2)
Lecture 1 contrasts reversible digital software environments (where edits can be rolled back and checked with unit tests) against physical robotics (partial camera views, irreversible contact, and loop delay). Using the cup-and-tower failure (`reach -> contact -> collapse -> feedback`), it bounds purely reactive control (Rodney Brooks) and organizes world modeling around **Representation**, **Prediction**, and **Interaction**.
Lecture 2 traces five historical lineages (Craik 1943, Tolman 1948, Wiener 1948, Bellman 1957, Kalman 1960, Conant & Ashby 1970, Shakey/STRIPS, System ID, MPC, Dyna, Schmidhuber 1990, SLAM, PILCO, World Models 2018, PlaNet/Dreamer, MuZero, JEPA, Genie 3, Marble) into one unified probabilistic formulation: encode history $h_t = (o_{\le t}, a_{<t})$ into latent state $z_t = E_\theta(h_t)$ and predict conditional future distributions $p_\theta(Y_{t+1:t+H} \mid z_t, a_{t:t+H-1})$.

## 2. Inside Executable Physics Simulators & the Sim-to-Real Gap (Lecture 3)
Lecture 3 dissects a single PushT `env.step(action)` in Gymnasium + Pymunk:
- Relative target $p^\star = p_t + 100 a_t$ on a `10 Hz` control clock divided into $K=10$ physics substeps of $dt = 10\text{ ms}$, driven by PD feedback $a_{\text{cmd}} = k_p(p^\star - p) - k_d v$.
- Semi-implicit Euler integration, broad/narrow contact detection, off-center impulses $J \to (\Delta v, \Delta \omega)$, Coulomb friction $|j_t| \le \mu j_n$, and 10 multi-contact solver iterations.
- Diagnoses five structural sources of the **sim-to-real gap**: sensing noise, parameter non-identifiability, rigid-vs-compliant model form mismatch, `50–100 ms` loop delay, and discontinuous contact-mode boundaries.

## 3. State-Space Models & Exact Belief-State Inference (Lecture 4 + Handwritten Notes)
Lecture 4 formalizes State-Space Models (SSMs) with Markov state $s_t$ vs. contextualized representation $z_t$:
- Proves noise-free observability ($\text{rank}(\mathcal{O}_H) = n$, e.g., two position measurements recover hidden velocity).
- Derives the exact Kalman predict-correct recursion for Linear-Gaussian SSMs (LGSSMs), illustrated by the worked 1D cross-covariance example ($P_{vp}^- = 1 \implies K_1 = [3/4, 1/4]^T$, updating hidden velocity from a position-only measurement).
- Names five explicit LGSSM limits: Markov sufficiency, nonlinear dynamics, nonlinear image observations, unimodal Gaussian collapse over multimodal branches, and time-varying drift.

## 4. What Evidence Does Not Establish
Local lecture decks establish exact belief filtering for Linear-Gaussian and discrete HMM systems, while explicitly bounding them away from high-dimensional nonlinear image observations where approximate variational or neural latent inference is required.

## Source: `research/deep-surveys/latent-planning-vs-imagined-policy-learning.md`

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

## Source: `research/deep-surveys/latent-world-models-and-jepa.md`

# Deep Survey: Latent World Models, JEPA & Imagined Policy Learning

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-06-representation-learning-ii.txt` (73 slides)
> - `raw-material/extracted/lecture-08-latent-world-models.txt` (67 slides)
> - `raw-material/extracted/lecture-09-planning-control-world-models.txt` (58 slides)
> - `raw-material/extracted/lecture-10-policy-value-world-models.txt` (72 slides)
> - `raw-material/resources/fetched/v-jepa-2-meta-ai.txt`, `dino-wm-world-models-on-pre-trained-visual-features-zhou-et-.txt`, `dreamerv3-hafner-et-al.txt`

## 1. The Core Problem: Pixel Variance vs. Controllable Dynamics
In visual control tasks such as PushT manipulation (Lecture 6), raw pixel squared error weights large high-variance background regions up to **90x** more heavily than small contact boundaries between the pusher and the T-block. A capacity-limited generative model trained strictly on pixel reconstruction therefore spends most of its representation budget memorizing lighting, shadows, and texture flicker rather than controllable contact geometry.

## 2. Joint-Embedding Predictive Architectures (JEPA) & Anti-Collapse Guards
Lecture 6 formalizes Yann LeCun's JEPA blueprint alongside DINO, BYOL, I-JEPA, V-JEPA, V-JEPA 2.1, and LeWorldModel:
- Instead of decoding predicted futures back to pixel space, an encoder maps context and target observations into a compact representation space and predicts the target embedding directly.
- Because predicting in representation space admits a trivial constant-output collapse solution, non-contrastive latent predictors rely on structural anti-collapse mechanisms: EMA target teachers with centering/sharpening (DINO), variance-covariance regularization (VICReg), or 1D Gaussian projection regularization (SIGReg / LeJEPA, scaling as $O(BMK)$ vs. $O(BM^2)$).
- Action-conditioned latent models (V-JEPA 2-AC, DINO-WM, LeWorldModel) condition the latent predictor on robot actions so planning searches directly inside the compact representation space.

## 3. Recurrent State-Space Models (RSSM) & Imagined Rollouts
Lectures 8–10 trace how latent world models handle partial observability and multi-step planning:
- **RSSM (PlaNet / Dreamer V1–V4):** Splits latent state into a deterministic recurrent memory $h_t$ and a stochastic state $u_t$, pairing an observation-grounded posterior with an observation-free prior for imagined rollouts.
- **Compounding Rollout Error:** Lecture 8 quantifies autoregressive drift under an error gain $g = 1.08$: by step 12, one-step error stays `0.160` while open-loop rollout error climbs to `5.823`.
- **Planning vs. Imagined Policy Learning:** Online MPC/CEM/MPPI (Lecture 9) pays an $I \times N \times M \times H$ rollout compute cost at every tick (e.g., LeWM uses $N=300, N_e=30, H=5$ across 30 CEM rounds). Dreamer (Lecture 10) amortizes planning by training actor and critic networks inside imagined latent rollouts using pathwise dynamics gradients and finite-horizon tail-value bootstrapping $V_\psi(x_H)$ to avoid greedy short-horizon traps (e.g., $H=2, \gamma=0.9$: Plan A `(5,0)` tail `0` scores `5.0`, whereas Plan B `(0,0)` tail `10` scores `8.1`).

## 4. What Evidence Does Not Establish
Local lecture texts establish latent-vs-pixel proxy savings and anti-collapse mechanics on benchmarks such as PushT, Reacher, and Minecraft/Atari suites (DreamerV3), but do not establish that latent predictors alone suffice when human operators require photorealistic visual audits or when tiny unmodeled contact edges are discarded by the encoder.

## Source: `research/deep-surveys/normalizing-flows-for-world-models.md`

# Deep Survey: Exact-Likelihood Normalizing Flows for World Models

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/special-topic-normalizing-flows-world-models.txt` (90 slides, 2 special-topic sessions)
> - `analysis/why-ladder/st-normalizing-flows-world-models.json`

## 1. Why Exact Likelihood Matters for World Models
Diffusion and flow-matching models produce crisp visual samples, but they cannot cheaply compute the exact continuous log-likelihood $\log p_\theta(x_{t+1} \mid h_t, a_t)$ of an arbitrary candidate state in a single pass. When a planner searches inside a learned world model, lacking exact likelihoods makes it hard to tell whether a predicted outcome is genuinely probable or an out-of-distribution hallucination, or to score distinct multimodal branches cleanly.

## 2. Scalable Autoregressive Transformer Flows (TARFlow, STARFlow, STARFlow-V)
The 90-slide CIS 6280 Special Topic traces how normalizing flows closed the quality gap against diffusion models:
- **Exact Change of Variables & Triangular Jacobians:** Stacking invertible affine coupling or autoregressive blocks (Real NVP, MAF, TARFlow) makes the Jacobian determinant trivial to compute (the product of diagonal entries), giving exact continuous log-likelihoods and exact bidirectional mapping between data and Gaussian base noise.
- **Noise-Augmented Likelihood & Tweedie Denoising:** Training continuous flows directly on low-dimensional image manifolds is unstable; adding calibrated noise during likelihood training and applying a Tweedie denoising step at output stabilizes training without sacrificing exactness.
- **Empirical Milestones:** **STARFlow** (3+ alternating autoregressive Transformer blocks) reaches **FID `2.40`** on image generation; **STARFlow-V** scales to video generation at **VBench `78.67 / 79.70`** with compute-optimal scaling; **STARFlow2** further refines scalable invertible architectures.

## 3. Normalizing Flow World Models (NFWM) & Geometry Shaping
Applying normalizing flows directly to action-conditioned control exposes a key geometric insight:
- Plain likelihood matching does not automatically align latent directions with controllable physical actions.
- Adding **inverse-dynamics geometry shaping** in **NFWM** lifts **Push-T planning success from `34%` to `86%`**.
- On multimodal branching tasks (*Teleport* and *Flappy Bird*), NFWM preserves sharp multi-branch densities without mode averaging, achieving a **6-step Flappy Bird collision readout of `0.97`** compared to `0.05–0.07` for baseline world models.

## 4. What Evidence Does Not Establish
The 90-slide special topic establishes competitive visual quality (FID `2.40`, VBench `78.67/79.70`) and strong planning/readout gains on Push-T and Flappy Bird, while noting that invertible-block compute overhead and large-scale 3D/4D physical-robot deployment remain early compared to latent diffusion DiTs.

## Source: `research/deep-surveys/spatial-3d-4d-pointworld-and-geometry.md`

# Deep Survey: 3D/4D Spatial World Representations & PointWorld Planning

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-15-3d-4d-representations.txt` (60 slides)
> - `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt` (63 slides)
> - `raw-material/resources/fetched/marble-world-labs.txt`
> - `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`

## 1. Separating World Geometry from Camera Rendering
Lecture 15 establishes a foundational boundary: a 2D video frame is only a camera projection ($P_{\text{cam}} = K[R \mid t]$) of a 3D dynamic scene. Predicting strictly in 2D image space entangles camera motion, occlusion, and lighting with object geometry, causing loop-closure drift when a camera orbits 360 degrees and revisits an earlier view.
- **Static 3D Representations:** Depth/pointmaps, meshes, sparse voxels / signed distance fields (SDFs), Neural Radiance Fields (NeRF volume rendering), and 3D Gaussian Splatting (3DGS tile rasterization).
- **Dynamic 4D & Physical State:** Persistent 3D point trajectories, scene flow, canonical deformations (D-NeRF, 4DGS, MoSE3, Neural Jacobian Fields), and physical parameters (mass, inertia, friction, restitution, elasticity, viscosity).

## 2. From 3D Geometry Recovery to Action-Conditioned 4D Prediction
Lecture 16 traces the progression from reconstruction to controllable 4D world modeling:
- **Feed-Forward 3D Geometry:** Pointmap regressors (DUSt3R, VGGT, VGGT-$\Omega$, CUT3R) infer metric/relative 3D structure directly from multi-view images without per-scene optimization.
- **Hindsight 4D Tracking vs. Future Forecasting:** Trackers (St4RTrack, SpatialTrackerV2, D4RT) recover motion in hindsight, whereas action-conditioned 3D/4D world models (VPM, PointWAM, 3DPWM, **PointWorld**) predict future 3D point trajectories directly from robot actions.
- **PointWorld Mechanism:** Embeds both scene points and robot forward-kinematics points in one shared 3D coordinate frame, trains with movement-weighted loss so static background points do not drown out moving objects, and executes closed-loop MPC re-observation.

## 3. World Labs Functional Taxonomy & Marble
The fetched World Labs taxonomy distinguishes **Renderers** (2D video generators with abundant internet data but weak 3D permanence) from **Simulators** (persistent 3D worlds such as Marble that enforce spatial consistency) and **Planners**.

## 4. What Evidence Does Not Establish
Local sources show clear geometric consistency gains from persistent 3D point representations, but highlight acute 3D/4D training-data scarcity and open challenges in modeling non-rigid contact deformation and hidden interior mass properties from visual observations alone.

## Source: `research/deep-surveys/world-action-models-and-executable-code-wms.md`

# Deep Survey: World-Action Models (WAMs), Sim-to-Real & Executable Code World Models

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt` (66 slides)
> - `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt` (63 slides)
> - `raw-material/extracted/lecture-19-llms-as-world-models.txt` (52 slides)
> - `raw-material/resources/fetched/openvla.txt`, `dreamzero.txt`, `daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`

## 1. Embodied Robotics: Sim-to-Real & Surrogate Policy Learning (Lecture 17)
Physical robots operate under proprioceptive, IMU, tactile, and contact-dynamics constraints with strict closed-loop latency budgets:
- Classical receding-horizon MPC (e.g., MIT Cheetah 3 foot-force optimization) achieves high-rate stability when rigid-body equations are known.
- Learned neural dynamics and differentiable GPU surrogates (e.g., **SuperMimic** on Unitree G1, achieving a **64x** imagined-step comparison against PPO-WM) accelerate offline policy learning, while system identification and domain randomization narrow the sim-to-real transfer gap.

## 2. From VLAs to Real-Time World-Action Models (Lecture 18)
Vision-Language-Action policies (RT-2, OpenVLA, $\pi_0$, $\pi_{0.5}$, $\pi_{0.7}$, GR00T N1.5) train primarily on scarce teleoperated action logs. **World-Action Models (WAMs)**—including DreamZero, UWM, DreamDojo, DreamGen, VERA, Fast-WAM, and LingBot-VA—co-train future visual/spatial prediction alongside motor actions so abundant video data shapes physical representations.
- **The Training-vs-Deployment Latency Split:** Lecture 18 highlights **Fast-WAM** (`190 ms` direct action decoding vs. `810 ms` synchronous imagine-then-act) and **LingBot-VA** (asynchronous overlapped visual imagination and action execution) as essential for meeting real-time robot control clocks.

## 3. LLMs & Executable Code as World Models (Lecture 19)
Lecture 19 decomposes LLM world modeling across four roles: state inference, policy, transition prediction, and reward evaluation (SayCan, ReAct, ASPIRE, PEAR, RAP).
- Pure natural-language self-evaluation suffers from fluent proxy blind spots (and reward-hacking gaps in Language-to-Rewards / Eureka).
- **Executable Code World Models** (WorldCoder counterexample-driven Python program revision, CWM 32B execution-trace training, Code World Models for General Game Playing) ground transition prediction in deterministic interpreter checks that immediately surface counterexamples.

## 4. What Evidence Does Not Establish
Local lecture decks verify Fast-WAM latency splits (`190 ms` vs. `810 ms`) and executable code revision in structured/programmatic domains, but note that unified long-horizon contact planning in unstructured physical environments remains unsolved.
