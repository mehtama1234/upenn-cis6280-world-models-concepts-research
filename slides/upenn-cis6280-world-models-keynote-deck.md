# UPenn CIS 6280 World Models and Physical AI — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** UPenn CIS 6280 + Joint-Embedding Video Predictors + NVIDIA Cosmos + DeepMind Genie

---

## Slide 01 · UPenn CIS 6280 World Models and Physical AI

*Photorealistic Video Generators Fail Real Robots Because Pixels Waste Capacity and Latency Breaks Control*

---

## Slide 02 · Five Plain Steps Explain How World Models Predict Action and Physics

*Physical world models succeed when they predict compact controllable states, anchor geometry in 3D, run inside real control ticks, and pass closed-loop physics tests.*

**Why-Question:** Why does generating photorealistic video frames often fail completely when a robot tries to use that video model to control physical objects?

- **What happens:** An action-conditioned world model maps sensory observations and robot actions into compact physical state transitions verified by real sensor feedback.
- **Why it works:** Focusing capacity on controllable physical geometry rather than irrelevant pixel textures yields fast, accurate predictions for real-time control.
- **Why it breaks:** Incentive or proxy gap: judging a world model by glossy video aesthetics rewards pretty textures while hiding severe physical control errors.
- **Disproof test:** Ask a newcomer to read these five steps and predict why a glossy 2D video generator loses badly to a compact 3D latent model on robot control.
- **Evidence:** Robotics and world-model research across joint-embedding video predictors, NVIDIA Cosmos, and DeepMind Genie separates visual rendering quality from closed-loop physical control utility.
- **Takeaway:** Predict controllable physical state — not raw pixels — and grade every world model strictly on closed-loop physical control.

<!-- Speaker Notes: Separate movie-making from physical intelligence right away — world models for robotics are judged by closed-loop action success, never frame beauty. -->

---

## Slide 03 · Action-Conditioned Latent Prediction Ignores Distractors That Break Pixel Reconstruction

*Reconstructing every camera pixel wastes model capacity on irrelevant background motion; joint-embedding latent predictors track only the physical variables actions actually change.*

**Why-Question:** Why does forcing a world model to reconstruct every camera pixel cause it to ignore the exact physical variables a robot needs to control?

- **What happens:** An action-conditioned encoder predicts future latent representations directly rather than reconstructing raw high-dimensional pixel frames.
- **Why it works:** Predicting in latent space strips away uncontrollable background variance and concentrates model capacity on action-relevant physics.
- **Why it breaks:** Incentive or proxy gap: pixel reconstruction optimizes visual similarity across every background pixel instead of controllable state accuracy.
- **Disproof test:** Inject strong background distractor motion into a controllable environment and compare planning accuracy for pixel reconstruction versus joint-embedding latent prediction.
- **Evidence:** Meta FAIR's joint-embedding video predictors demonstrated that latent-space action-conditioned prediction outperforms pixel-reconstruction video models on physical planning under visual noise.
- **Takeaway:** Train physical world models to predict action-conditioned latent transitions, never raw pixel reconstruction.

<!-- Speaker Notes: That single insight — stop reconstructing blowing leaves, predict controllable latent state — is why joint-embedding video predictors exist. -->

---

## Slide 04 · Self Forcing and Few-Step Flow Maps Stop Long-Horizon Rollout Drift

*Training only on clean ground-truth frames leaves video predictors helpless when their own outputs drift; Self Forcing and distilled flow maps stabilize long rollouts at real-time speed.*

**Why-Question:** Why do sequential video world models look crisp on frame three and then melt into distorted chaos fifty frames later?

- **What happens:** Training on self-generated rollouts eliminates teacher-forcing mismatch, while Flow Maps compress multi-step continuous trajectories into few direct steps.
- **Why it works:** Matching training rollouts to test-time self-feedback prevents compounding drift, and direct flow maps eliminate slow iterative sampling loops.
- **Why it breaks:** Feedback or delay limit: training only on clean ground-truth histories leaves sequential models helpless once their own predictions drift slightly.
- **Disproof test:** Compare long-horizon rollout stability under teacher forcing versus Self Forcing, and compare multi-step Euler diffusion against few-step Flow Maps.
- **Evidence:** Self Forcing and Flow Map step-compression studies demonstrate dramatic reductions in long-horizon sequential video drift alongside real-time interactive generation.
- **Takeaway:** Train sequential world models on their own rollouts with Self Forcing, and distill slow sampling into few-step Flow Maps.

<!-- Speaker Notes: Real-time interactive world models require both halves: Self Forcing for stability and Flow Maps for speed. -->

---

## Slide 05 · Persistent 3D Point Anchors Preserve Room Geometry Across Full 360-Degree Turns

*Unanchored 2D frame predictors forget furniture and walls the moment a camera turns away; grounding scenes in persistent 3D point anchors enforces geometric permanence.*

**Why-Question:** Why does a 2D video world model forget what a room looked like the moment a camera turns in a full circle and looks back?

- **What happens:** The world model stores persistent 3D geometric point anchors and projects views from shared 3D structure rather than chaining unanchored 2D frames.
- **Why it works:** Explicit 3D coordinate permanence enforces rigid geometric consistency across arbitrary camera rotations and long revisits.
- **Why it breaks:** Boundary constraint: unanchored 2D rollouts violate Euclidean 3D geometry and cannot preserve object permanence across full 360-degree loops.
- **Disproof test:** Rotate a camera 360 degrees back to its origin and measure loop-closure reprojection drift for unanchored 2D frame rollout versus persistent 3D anchors.
- **Evidence:** Spatial 3D/4D world models (such as PointWorld and 3D-grounded SLAM predictors) confirm explicit 3D point memory eliminates 2D loop-closure drift.
- **Takeaway:** Anchor spatial world models in persistent 3D geometry so scenes stay physically consistent when cameras move and return.

<!-- Speaker Notes: Without persistent 3D anchors, a world model forgets the room right behind its back. -->

---

## Slide 06 · Fast Direct Action Decoding Beats Slow Synchronous Imagination in Real-Time Control

*Physical objects keep moving while a model renders video; decoupling rich world-model training from fast direct action decoding keeps real-time robot control stable under friction shifts.*

**Why-Question:** Why does pausing a physical robot for nearly a second to simulate future video frames make its real-world control dramatically worse?

- **What happens:** Rich world-model dynamics shape representations during training, while test-time control executes fast direct action decoding inside real-time tick budgets.
- **Why it works:** Eliminating multi-tick imagination stalls keeps closed-loop robot commands synchronized with fast physical contact and friction shifts.
- **Why it breaks:** Waiting or movement limit: any synchronous imagination latency longer than the physical dynamics timescale destabilizes closed-loop control.
- **Disproof test:** Compare robot tracking stability under sudden surface friction shifts for slow synchronous-imagination WAM versus fast direct action decoding.
- **Evidence:** Real-time World-Action Model studies (such as Fast-WAM) show synchronous video imagination degrades tracking under contact shifts unless test-time decoding is decoupled.
- **Takeaway:** Never stall a real-time robot control loop for slow synchronous video imagination; use world models to train fast direct controllers.

<!-- Speaker Notes: In physical robotics, latency is stability — never pause a live control loop to watch an imagined movie. -->

---

## Slide 07 · Closed-Loop Kalman Belief Filtering Beats Both Raw Sensors and Open-Loop Rollouts

*Open-loop physics rollouts drift away unchecked while raw sensors jitter; closed-loop belief filtering fuses dynamics predictions with live measurements weighted by exact uncertainty.*

**Why-Question:** Why does combining an imperfect physical model with noisy live sensors outperform trusting either the simulator or the sensors alone?

- **What happens:** A belief filter alternates dynamics prediction with live sensor correction, weighting each update by its exact noise variance.
- **Why it works:** Sensor updates eliminate open-loop drift while dynamics predictions smooth away raw sensor noise in one unified estimate.
- **Why it breaks:** Information limit: dropping live sensor feedback causes unbounded open-loop drift, while ignoring dynamics leaves raw measurement noise unfiltered.
- **Disproof test:** Compare tracking accuracy across open-loop rollout, raw noisy sensor readings, and closed-loop Kalman belief filtering on the same physical trajectory.
- **Evidence:** Six decades of aerospace and robotics state estimation prove closed-loop Kalman and particle belief filters strictly dominate both open-loop rollout and raw sensing.
- **Takeaway:** Always run world models inside a closed-loop belief filter anchored continuously by live physical sensor updates.

<!-- Speaker Notes: Neither model alone nor sensor alone beats closed-loop belief fusion. -->

---

## Slide 08 · Terminal Value Bootstrapping and Amortized Policies Cure Short-Horizon Myopia

*Finite planning windows miss delayed rewards and cliffs right past the horizon; terminal value functions restore foresight, and Dreamer-style policy amortization removes online search lag.*

**Why-Question:** Why does a short-horizon planner pick immediate small rewards over much larger delayed gains, and why is online search too slow for fast robots?

- **What happens:** A terminal value function estimates returns beyond the finite planning horizon, and offline imagined policy training amortizes test-time search into one forward pass.
- **Why it works:** Bootstrapping restores long-horizon foresight without long rollouts, while policy amortization removes massive test-time search latency.
- **Why it breaks:** Boundary constraint: cutting off a finite planning horizon without a terminal value estimate blinds the planner to delayed rewards and cliff hazards.
- **Disproof test:** Compare short-horizon planning with and without terminal value bootstrapping on a delayed-reward task, and compare online search latency against an amortized policy.
- **Evidence:** TD-MPC2 and DreamerV3 established terminal value bootstrapping and amortized imagined policy learning as the standard solution to horizon myopia and test-time search lag.
- **Takeaway:** Always attach a terminal value estimate to finite-horizon planning and amortize heavy search into fast test-time policies.

<!-- Speaker Notes: Terminal values cure myopia, and policy amortization turns heavy test-time search into one millisecond forward pass. -->

---

## Slide 09 · Exact Flow Likelihoods Block Blurred Averages and Impossible Planner Hallucinations

*Mean-squared-error predictors blur two valid physical futures into an impossible middle; exact normalizing-flow likelihoods preserve sharp branches and veto hallucinated teleports.*

**Why-Question:** Why do mean-squared-error predictors blur two valid physical futures into an impossible average, and how do exact likelihood models block hallucinated plans?

- **What happens:** Normalizing-flow world models assign exact probability densities to future states, cleanly distinguishing multimodal physical branches from impossible transitions.
- **Why it works:** Exact likelihoods preserve sharp multimodal futures and supply a reliable score to veto physically impossible planner exploits.
- **Why it breaks:** Information limit: unimodal regression averages collapse multimodal physics into invalid states and cannot flag out-of-distribution hallucinations.
- **Disproof test:** Compare transition likelihoods assigned to valid multimodal branches, blurred mode averages, and out-of-distribution teleports under a normalizing-flow model.
- **Evidence:** Exact-likelihood normalizing-flow and energy-based world models prevent planner exploitation by penalizing out-of-distribution transitions explicitly.
- **Takeaway:** Use exact likelihood or multimodal density models so planners preserve real branches and reject impossible physics hallucinations.

<!-- Speaker Notes: Exact likelihood gives a planner a mathematical veto against impossible blurred middles and teleporting exploits. -->

---

## Slide 10 · Evaluating World Models by Visual Beauty Misleads Robotics and Physical AI Teams

*Video quality metrics reward sharp textures and cinematic lighting while ignoring gravity, 3D permanence, and control latency — selecting glossy renderers that fail closed-loop tasks.*

**Why-Question:** Why do video quality metrics like FVD or human visual preference scores routinely pick the wrong world model for robotics and physical AI?

- **What happens:** World models are benchmarked directly inside closed-loop physical control tasks rather than ranked by passive visual fidelity metrics.
- **Why it works:** Closed-loop control tests geometry, latency, contact physics, and action causality simultaneously under real feedback.
- **Why it breaks:** Incentive or proxy gap: optimizing visual-aesthetic benchmarks rewards cinematic rendering while ignoring the physics and speed needed for real action.
- **Disproof test:** Rank candidate world models by passive visual quality scores versus closed-loop physical control success and compare the resulting selections.
- **Evidence:** Embodied AI and CIS 6280 evaluation frameworks show passive video fidelity scores correlate poorly with closed-loop manipulation and navigation success.
- **Takeaway:** Never select a physical world model from visual video scores alone — benchmark strictly on closed-loop physical task success.

<!-- Speaker Notes: Pretty video demos hide broken physics — always evaluate a world model inside a closed control loop. -->

---

## Slide 11 · Compact 3D Latent Predictors Anchored to Real Sensors Will Power Physical AI Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, real-world robotics and industrial autonomy will run on compact 3D latent predictors with fast direct decoding rather than pixel-heavy video generators.*

**Why-Question:** Why will compact 3D latent world models beat giant pixel-generating video models for real physical robotics over the next five years?

- **What happens:** Production physical AI combines 3D-anchored latent predictors, Self-Forcing training, closed-loop sensor filtering, and fast amortized action decoding.
- **Why it works:** Predicting compact physical state inside real-time control ticks satisfies both geometric permanence and hardware latency limits simultaneously.
- **Why it breaks:** Waiting or movement limit: any world model too slow for real physical tick rates or unanchored from live sensors fails on real hardware.
- **Disproof test:** Compare real-robot closed-loop task success, control latency, and watt draw over twelve months between pixel video planners and 3D latent Fast-WAM controllers.
- **Evidence:** [3-5 Year Outlook] Grounded in joint-embedding video predictors, Fast-WAM, PointWorld, and DreamerV3 architectural trajectories across physical AI labs.
- **Takeaway:** Build world models around compact 3D state, live sensor resets, and millisecond direct control — leave pixel movies for visual demos.

<!-- Speaker Notes: Compact 3D latent state, live sensor grounding, and fast direct control will win the physical world from 2027 to 2031. -->
