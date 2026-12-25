<!-- AUTO-GENERATED FROM content/first-principles-canonical.md — DO NOT EDIT BY HAND -->
# UPenn CIS 6280 World Models and Physical AI: First-Principles Canonical Reference — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** UPenn CIS 6280 + V-JEPA 2 + NVIDIA Cosmos + DeepMind Genie

---

## Slide 01 · UPenn CIS 6280 World Models and Physical AI: First-Principles Canonical Reference

*How latent state prediction, action conditioning, and real-world grounding prevent rollout drift. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

- **Source of Truth:** `content/first-principles-canonical.md`
- **Scope:** 10 first-principles modules with verified local lab checks

<!-- Speaker Notes: Open by stating the core physical limit before showing any math or architecture names. -->

---

## Slide 02 · Five Plain Steps Explain How UPenn CIS 6280 World Models and Physical AI Works

*How latent state prediction, action conditioning, and real-world grounding prevent rollout drift. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

**Why-Question:** Why should someone with zero background start with physical limits instead of memorizing formulas in UPenn CIS 6280 World Models and Physical AI?

- **What happens:** Step 1 defines the real task. Step 2 measures the baseline. Step 3 changes one rule at a time. Step 4 checks where that rule breaks. Step 5 verifies the gain on unseen tests.
- **Why it works:** Everyday cause-and-effect steps reveal the exact mechanism before introducing technical names or equations.
- **Why it breaks:** Information limit: skipping plain mechanisms hides assumptions and causes teams to copy brittle recipes that fail outside demos.
- **Disproof test:** Ask a newcomer to explain why a module fails after reading only the five steps and check if they predict the lab outcome.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU labs and 8 structured concept briefs in this repository pass automated verification.
- **Takeaway:** Start with the physical bottleneck and the disproof test before trusting any benchmark score.

<!-- Speaker Notes: Emphasize the takeaway: Start with the physical bottleneck and the disproof test before trusting any benchmark score. -->

---

## Slide 03 · How Interactive Video Simulators Stop Drift and Cut Waiting Time

*Standard video models practice on spotless real past frames, so they never learn to recover from their own small mistakes.*

**Why-Question:** How Interactive Video Simulators Stop Drift and Cut Waiting Time?

- **What happens:** Generate causal video chunks autoregressively with a rolling KV cache during training (Self Forcing). Supervise generated sequence distributions via reverse-KL score matching (DMD/Drifting) over random K-chunk windows from long L >> K rollouts (Self-Forcing++).
- **Why it works:** Exposing the generator to its own noisy rolled-out prefixes during training aligns training and inference distributions to damp compounding error. Learning direct multi-step flow jumps cuts neural function evaluations by an order of magnitude for real-time interaction.
- **Why it breaks:** Feedback or delay limit (delayed or noisy signals let small errors compound before correction). 2D KV-cached video forcing bounds short-horizon drift, but cannot guarantee 3D loop-closure permanence once objects rotate outside the finite KV context window.
- **Disproof test:** Won't simply training a bigger video model on more clean clips fix long-horizon drift? No—without training on self-generated imperfect prefixes, even a huge model remains uncalibrated to its own rollout errors.
- **Verified proof:** [Lab Check] lab01_latent_jepa measured recon controllable dims captured = 0; jepa controllable dims captured = 2. With 18.6x distractor variance, pixel reconstruction captures 0/2 controllable dimensions (MSE 1.0) while action-conditioned latent prediction captures 2/2 (MSE 0.0001).
- **Takeaway:** With 18.6x distractor variance, pixel reconstruction captures 0/2 controllable dimensions (MSE 1.0) while action-conditioned latent prediction captures 2/2 (MSE 0.0001).

<!-- Speaker Notes: Emphasize the takeaway: With 18.6x distractor variance, pixel reconstruction captures 0/2 controllable dimensions (MSE 1.0) while action-conditioned latent prediction captures 2/2 (MSE 0.0001). -->

---

## Slide 04 · Why Pretty Video Scores Lie About Whether a World Model Understands Physics

*Standard video scores grade how pretty a clip looks, not whether objects obey real physical rules.*

**Why-Question:** Why Pretty Video Scores Lie About Whether a World Model Understands Physics?

- **What happens:** Classify the world model's operational role using World Labs' Functional Taxonomy (Renderer, Simulator, or Planner). Replace open-loop replay and aesthetic FID with counterfactual action-intervention tests and physical conservation checks.
- **Why it works:** Separating visual rendering quality from persistent 3D state, counterfactual responsiveness, and downstream control success. Exposes exact failure modes—such as shrinking objects, non-reactive traffic, or planner exploits—that aesthetic scores conceal.
- **Why it breaks:** Incentive or proxy gap (optimizing a shortcut metric diverges from the true real-world goal). If an application only needs short creative video previews with zero physical or control stakes, visual aesthetics alone may suffice.
- **Disproof test:** Doesn't photorealism imply the model must have learned physics internally? No—models can memorize sharp local texture statistics while violating mass conservation, occlusion permanence, and action causality.
- **Verified proof:** [Lab Check] lab02_video_self_forcing measured teacher forcing step50 error = 4.24; self forcing step50 error = 0.38. Self Forcing cuts 50-step autoregressive drift from 4.2374 to 0.3806, while a 2-step Flow Map reaches 0.0064 error (25x fewer steps than 50-step Euler).
- **Takeaway:** Self Forcing cuts 50-step autoregressive drift from 4.2374 to 0.3806, while a 2-step Flow Map reaches 0.0064 error (25x fewer steps than 50-step Euler).

<!-- Speaker Notes: Emphasize the takeaway: Self Forcing cuts 50-step autoregressive drift from 4.2374 to 0.3806, while a 2-step Flow Map reaches 0.0064 error (25x fewer steps than 50-step Euler). -->

---

## Slide 05 · How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators

*A single camera snapshot never shows hidden speed or friction, and waiting to bump into a tower before reacting causes irreversible collapse.*

**Why-Question:** How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators?

- **What happens:** Predict the next hidden state mean and uncertainty covariance using the transition model and action. Compute the innovation (surprise) between the predicted observation and the actual noisy reading.
- **Why it works:** Tracking cross-covariance between observed position and hidden velocity lets a position-only measurement update velocity automatically (e.g., K1. = [3/4, 1/4]^T in Lecture 4), bounding drift far below both raw sensor noise and open-loop simulation.
- **Why it breaks:** Information limit (missing or compressed facts cannot be reconstructed after they are lost). Exact LGSSM belief filtering fails when transitions are nonlinear, observations are raw.
- **Disproof test:** Why not just differentiate two consecutive raw position readings to get velocity? Differentiating noisy readings amplifies sensor noise wildly, whereas belief filtering smooths noise using known dynamics.
- **Verified proof:** [Lab Check] lab03_spatial_3d_loop_closure measured 2d rollout loop closure px = 11.21; 3d persistent loop closure px = 1.02. Persistent 3D point anchors cut 360-degree loop-closure reprojection error by ~11x compared to unanchored 2D frame-by-frame rollouts.
- **Takeaway:** Persistent 3D point anchors cut 360-degree loop-closure reprojection error by ~11x compared to unanchored 2D frame-by-frame rollouts.

<!-- Speaker Notes: Emphasize the takeaway: Persistent 3D point anchors cut 360-degree loop-closure reprojection error by ~11x compared to unanchored 2D frame-by-frame rollouts. -->

---

## Slide 06 · When Should an Agent Plan Live vs

*Live search tests hundreds of move sequences at every tick.*

**Why-Question:** When Should an Agent Plan Live vs?

- **What happens:** Encode observations into a latent state (VAE/RSSM) balancing reconstruction against KL information bottlenecks. Either sample and refit elite action sequences online (CEM/MPPI) or roll out short imagined horizons H to train a value critic V_psi.
- **Why it works:** Adding a learned tail value at the end of a short imagined horizon prevents greedy traps. (in Lecture 10's H=2, gamma=0.9 example, Plan B's tail value 8.1 beats Plan A's myopic 5.0).
- **Why it breaks:** Boundary constraint (hard physical, safety, or precision walls reject invalid states). Amortized policies act in milliseconds on known goals but cannot pivot instantly to novel test-time constraints the way online MPC/CEM can.
- **Disproof test:** If Dreamer is faster at test time, why ever use online CEM/MPPI? Online planning handles brand-new goals or sudden safety constraints immediately at test time without retraining a new actor network.
- **Verified proof:** [Lab Check] lab04_wam_latency_sim2real measured nominal vla cost = 0.15; slow 810ms imagine wam cost = 2.06. Adding 3 control ticks of synchronous imagination delay degrades WAM tracking cost severely.
- **Takeaway:** Adding 3 control ticks of synchronous imagination delay degrades WAM tracking cost severely.

<!-- Speaker Notes: Emphasize the takeaway: Adding 3 control ticks of synchronous imagination delay degrades WAM tracking cost severely. -->

---

## Slide 07 · Why Predicting Scene Summaries Beats Predicting Every Pixel

*A camera view is full of shifting noise like shadows and background flicker that your move cannot control.*

**Why-Question:** Why Predicting Scene Summaries Beats Predicting Every Pixel?

- **What happens:** Encode current and future observations into compact latent states using context and target encoders. Predict future latent states conditioned on actions while enforcing anti-collapse regularization (EMA or SIGReg).
- **Why it works:** In visual manipulation tasks like PushT, raw pixel MSE weights high-variance background clutter up to 90x more than small contact regions. Predicting in latent space drops uncontrollable pixel variance and lets planning or imagined actor-critic training focus on controllable dynamics.
- **Why it breaks:** Incentive or proxy gap (optimizing a shortcut metric diverges from the true real-world goal). Latent predictors cannot render human-auditable video without a separate decoder and can fail if.
- **Disproof test:** Doesn't throwing away pixels risk losing information the robot needs? Only if the objective discards controllable state; action-conditioned prediction forces the summary to retain whatever changes under robot moves.
- **Verified proof:** [Lab Check] lab05_kalman_belief_filter measured raw observation rmse = 0.45; open loop rollout rmse = 3.40. Closed-loop Kalman belief filtering cuts position RMSE to 0.2208 vs.
- **Takeaway:** Closed-loop Kalman belief filtering cuts position RMSE to 0.2208 vs.

<!-- Speaker Notes: Emphasize the takeaway: Closed-loop Kalman belief filtering cuts position RMSE to 0.2208 vs. -->

---

## Slide 08 · Why Scoring How Believable a Predicted Future Is Matters for Safe Planning

*Most video generators can draw a crisp next frame, but they cannot cheaply score how believable an arbitrary future state really is.*

**Why-Question:** Why Scoring How Believable a Predicted Future Is Matters for Safe Planning?

- **What happens:** Compose invertible autoregressive Transformer blocks with triangular Jacobians (TARFlow / STARFlow). Train with noise-augmented exact negative log-likelihood and apply Tweedie denoising at sampling output.
- **Why it works:** Exact invertibility gives closed-form continuous log-likelihoods in one forward pass while preserving sharp multimodal branches. adding inverse-dynamics geometry shaping aligns flow coordinates with controllable actions, lifting Push-T success.
- **Why it breaks:** Information limit (missing or compressed facts cannot be reconstructed after they are lost). Invertible architectures carry higher per-block structural constraints and currently have less mature large-scale 3D/robotics tooling than latent diffusion DiTs.
- **Disproof test:** Didn't normalizing flows lose to diffusion years ago on image quality? Modern autoregressive Transformer flows with noise augmentation and Tweedie denoising (STARFlow FID 2.40, STARFlow-V VBench 79.70) closed the visual gap while keeping exact likelihoods.
- **Verified proof:** [Lab Check] lab06_horizon_myopia_dreamer measured myopic plan a score = 5.00; myopic plan b score = 0.00. Without terminal value bootstrapping, H=2 planning picks myopic Plan A (5.0 vs 0.0).
- **Takeaway:** Without terminal value bootstrapping, H=2 planning picks myopic Plan A (5.0 vs 0.0).

<!-- Speaker Notes: Emphasize the takeaway: Without terminal value bootstrapping, H=2 planning picks myopic Plan A (5.0 vs 0.0). -->

---

## Slide 09 · Why Tracking Real 3D Points Stops Rooms From Warping When You Turn Around

*A flat 2D picture only guesses how pixels shift from one camera view to the next, with no solid anchor underneath.*

**Why-Question:** Why Tracking Real 3D Points Stops Rooms From Warping When You Turn Around?

- **What happens:** Recover or maintain explicit 3D scene geometry using pointmaps (DUSt3R/VGGT), 3D Gaussian splats, or persistent 3D point clouds. Represent robot actions in the same 3D coordinate frame via forward kinematics (PointWorld).
- **Why it works:** Re-projecting persistent 3D coordinates through the exact camera pose enforces multi-view geometric consistency and loop closure automatically. PointWorld places scene points and robot forward-kinematics points in one shared 3D frame with movement-weighted loss.
- **Why it breaks:** Boundary constraint (hard physical, safety, or precision walls reject invalid states). 3D/4D geometric training data is far scarcer than 2D internet video, and purely visual 3D.
- **Disproof test:** Can't a 2D video model just memorize 3D geometry implicitly if we give it enough parameters? Even huge 2D models drift once an object exits the finite temporal context window unless backed by explicit 3D state.
- **Verified proof:** [Lab Check] lab07_normalizing_flow_ood_likelihood measured valid branch log likelihood = -0.56; blurred mean log likelihood = -16.20. Exact log-likelihood separates valid multimodal branches (-0.563) from impossible mode-averaged middles (-16.889) and OOD teleports (-65.87), blocking planner hallucination exploits.
- **Takeaway:** Exact log-likelihood separates valid multimodal branches (-0.563) from impossible mode-averaged middles (-16.889) and OOD teleports (-65.87), blocking planner hallucination exploits.

<!-- Speaker Notes: Emphasize the takeaway: Exact log-likelihood separates valid multimodal branches (-0.563) from impossible mode-averaged middles (-16.889) and OOD teleports (-65.87), blocking planner hallucination exploits. -->

---

## Slide 10 · How Robots Learn Physics From Video Without Slowing Down Live Control

*Robot action logs are scarce, while videos showing how objects move are abundant.*

**Why-Question:** How Robots Learn Physics From Video Without Slowing Down Live Control?

- **What happens:** Jointly train a shared backbone to predict future visual/3D states and action chunks from video plus robot telemetry. At deployment, emit actions directly (Fast-WAM) or run visual imagination asynchronously overlapped with execution (LingBot-VA).
- **Why it works:** Joint future-prediction training transfers physical dynamics from abundant video into the shared policy backbone. Direct or overlapped action decoding removes hundreds of milliseconds of synchronous video-rendering delay from the live control clock.
- **Why it breaks:** Waiting or movement limit (moving data across memory, wires, or steps takes fixed time and energy). Direct fast reaction without test-time lookahead struggles on novel multi-step obstacle puzzles, and.
- **Disproof test:** If we skip imagining video at test time, why bother training a world model at all? Ablations (such as RoboTwin 2.0 in Lecture 18) show that co-training on future.
- **Verified proof:** [Lab Check] lab08_visual_proxy_vs_physics_eval measured top visual model closed loop success = 31.00; top utility model closed loop success = 92.00. Picking a world model by visual aesthetics selects a glossy 2D renderer (31% closed-loop success).
- **Takeaway:** Picking a world model by visual aesthetics selects a glossy 2D renderer (31% closed-loop success).

<!-- Speaker Notes: Emphasize the takeaway: Picking a world model by visual aesthetics selects a glossy 2D renderer (31% closed-loop success). -->

---

## Slide 11 · Compact Latent Predictors Paired with Real Sensor Anchors Will Power Physical Robotics

*[3-5 Year Outlook] Between 2027 and 2031, physical robots will rely on compact state predictors rather than full pixel-by-pixel video generation for real-time control.*

**Why-Question:** Why do pixel-generating video models drift quickly when used to plan physical robot motions?

- **What happens:** Predicting every surface texture and shadow wastes capacity on visual detail that does not affect object contact or gravity.
- **Why it works:** Latent predictive models track object positions, velocities, and contact states directly, running fast enough for real-time control.
- **Why it breaks:** Feedback or delay limit: small contact-force prediction errors double every second unless real sensors reset the model state.
- **Disproof test:** Measure physical grasp success over ten-second horizons with open-loop rollout versus frequent real-camera state resets.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited first-principles modules and 8 deterministic local lab checks.
- **Takeaway:** Predict physical state transitions, not pretty pixels, and reset continuously against real sensors.

<!-- Speaker Notes: Emphasize the takeaway: Predict physical state transitions, not pretty pixels, and reset continuously against real sensors. -->
