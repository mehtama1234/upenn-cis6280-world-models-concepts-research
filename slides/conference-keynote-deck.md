---
title: "How World Models Predict Physical Action Without Fooling Themselves"
course: "UPenn CIS 6280: World Models (Fall 2026, Jiatao Gu)"
document_type: "conference_keynote_deck"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
evidence_ledger: "data/exports/lab-verification-results.json"
---

# How World Models Predict Physical Action Without Fooling Themselves

*Conference keynote deck synthesizing twenty lectures, thirty-five syllabus readings, and eight deterministic verification experiments from UPenn CIS 6280.*

---

## World Models Succeed When They Predict Actionable Physics Rather Than Sharp Pixels

- Every physical world model turns noisy measurements into state estimates, forecasts how candidate actions change that state, and corrects drift with live feedback.
- Verified experiments across the course measure `10.96x` tighter full-orbit spatial consistency, `25x` fewer generation steps, and `+61.0` percentage points saved when models are selected by task utility rather than visual polish.
- **Speaker Notes:** This talk assumes no background in machine learning, robotics, or probability. We start with the five physical operations inside every world model and walk through eight deterministic experiments showing where current architectures hold up and where they fail.

---

## Every Physical World Model Runs One Closed Loop From Noisy Sensors to Corrected Action

- **Read noisy sensors:** Cameras and joint encoders record partial, jittery measurements of the scene.
- **Estimate hidden physical state:** Combine new readings with prior estimates to recover unmeasured position, speed, and mass.
- **Predict next state given an action:** Compute how a chosen motor command shifts the physical state at the next time step.
- **Score candidate action plans:** Evaluate several action sequences inside the predictor before moving hardware.
- **Execute and correct with live measurements:** Act in the physical environment, read fresh sensors, and cancel state drift.

![Overview of the closed physical world model loop](assets/world_models_overview_25d.jpg)

- **Speaker Notes:** Every system across all twenty lectures runs this exact five-part loop. Whenever a deployed world model breaks, one part of the loop failed: noisy sensing, cluttered state encoding, compounding forecast drift, slow action planning, or missing sensor feedback.

---

## Six Physical and Mathematical Limits Govern Where Every World Model Succeeds or Breaks

- **Hidden information:** Raw sensor frames conceal speed, mass, and split future paths; recovery requires recursive filtering and exact probability scoring.
- **Proxy-objective gap:** Optimizing or grading models on sharp pixels rewards visual gloss instead of controllable physical state.
- **Horizon and geometry boundaries:** Truncating search too early or discarding three-dimensional coordinates breaks physical continuity.
- **Self-fed feedback error:** Predictors trained only on clean ground-truth history drift rapidly when fed their own noisy outputs at test time.
- **Control-loop waiting:** Waiting for slow video generation leaves physical hardware moving on stale commands.
- **Out-of-sample friction and contact shifts:** Real surfaces change friction and contact behavior outside recorded training trajectories.
- **Speaker Notes:** Rather than memorizing isolated paper names, every architectural choice in the course maps to one of these six physical or mathematical limits. Each experiment below isolates one limit directly.

---

## Blending Dynamics Forecasts With Live Sensor Readings Cuts Position Error Below Either Alone

- Raw noisy sensors pass measurement jitter directly into motor commands, leaving `0.4507` average position error.
- Blind open-loop prediction without sensor correction accumulates integration drift to `3.3985` average position error.
- A closed-loop Kalman belief filter combines the dynamics forecast with live sensor updates, cutting average position error to `0.2208`.
- **Falsification test:** When both sensor noise and dynamics noise are zero, recursive filtering adds no improvement over reading the raw sensor directly.
- **Speaker Notes:** Trusting a single sensor frame injects noise, while running a dynamics model blind lets small errors compound. Weighting the dynamics forecast against live measurements cuts error by more than half relative to raw sensing and more than fifteenfold relative to blind rollout (`lab05_kalman_belief_filter`).

---

## Pixel Reconstruction Wastes Model Capacity on Uncontrollable Background Motion

- In scenes where uncontrollable background variance is `18.61x` larger than controllable robot motion, pixel reconstruction spends its capacity reproducing background clutter.
- Under that background noise, pixel reconstruction captures `0/2` controllable state dimensions and incurs `1.0` planning squared error.
- Action-predictive compact state learning drops pixel decoding, capturing `2/2` controllable dimensions and lowering planning squared error to `0.0001`.
- **Falsification test:** Remove all uncontrollable background distractors so every pixel responds to robot actions; pixel reconstruction recovers the controllable state.
- **Speaker Notes:** Reconstructing every pixel forces training gradients to follow whichever pixels vary most. When uncontrollable background motion dominates scene variance, pixel loss crowds out the smaller controllable robot variables (`lab01_latent_jepa`).

---

## Dropping Pixel Decoders Keeps Only the State Variables That Respond to Actions

- Encode the current camera frame into a small numeric state vector rather than keeping raw pixel grids.
- Pass that compact state and the proposed action into a forward dynamics predictor to forecast the next compact state.
- Measure prediction error directly against the encoded future observation without reconstructing an image.
- Uncontrollable background textures cannot be predicted from robot actions, so the encoder discards them during training.
- **Speaker Notes:** Self-supervised visual predictors across Lectures 05–08 remove the pixel decoder during state learning so background variance cannot dominate parameter updates.

---

## Terminal Value Estimates Fix Short-Horizon Planning Myopia Without Infinite Search

- A two-step planner sees only immediate rewards and ignores payoffs that arrive at step three or later.
- Without a terminal value estimate at the cutoff, two-step search selects inferior Plan A (`5.0`) over Plan B (`0.0`).
- Attaching a learned terminal value function at step two summarizes remaining future returns and flips the choice to optimal Plan B (`8.1` vs `5.0`).
- **Falsification test:** Set all rewards after step two to zero; removing the terminal value estimate leaves the chosen plan unchanged.
- **Speaker Notes:** Stopping search at a fixed horizon introduces a hard boundary error. A learned value estimate at the final step accounts for delayed payoffs without unrolling trajectories indefinitely (`lab06_horizon_myopia_dreamer`).

---

## Pre-Trained Action Policies Cut Per-Tick Planning From Forty-Five Thousand Steps to One

- Online multi-step trajectory search tests hundreds of candidate action sequences at every control tick, burning `45,000` simulated steps per tick.
- Training an action policy offline inside the learned world model compresses repeated trajectory search into fixed network weights.
- At deployment time, the pre-trained policy selects an action in `1` forward step per control tick.
- **Trade-off:** Online trajectory search adapts immediately when goals change; pre-trained policies meet strict real-time hardware budgets.
- **Speaker Notes:** Running forty-five thousand simulated steps inside every control tick exceeds live robotics latency budgets. Moving that search offline lets deployed hardware act in a single forward pass (`lab06_horizon_myopia_dreamer`).

---

## Training on Self-Generated Frames Halts Fifty-Step Video Rollout Drift

- Standard video training supplies clean ground-truth frames as history at every step, leaving the predictor unprepared for its own errors.
- Over fifty generated frames, ground-truth history training drifts to `4.2374` rollout error.
- Self-fed video training runs the model on its own generated frames during training and penalizes drift, lowering fifty-step error to `0.3806`.
- **Falsification test:** Evaluate only single-step prediction from clean ground truth; self-fed training shows no advantage when no feedback loop runs.
- **Speaker Notes:** Clean training history hides compounding error until deployment. Exposing the predictor to its own noisy prefixes during training teaches error-correcting updates (`lab02_video_self_forcing`).

---

## Two-Step Flow Shortcuts Beat Fifty-Step Integration With Twenty-Fivefold Fewer Evaluations

- Standard fifty-step Euler integration reaches `0.02` error but requires fifty sequential neural evaluations for every generated frame.
- Forcing plain Euler integration into two large steps degrades accuracy to `0.5183` error.
- A learned two-step flow shortcut reaches `0.0064` error using `25x` fewer evaluations than fifty-step Euler integration.
- **Causal mechanism:** Direct flow shortcuts learn the curved path integral between noise and frame instead of stepping along short straight tangents.
- **Speaker Notes:** Real-time video generation requires cutting sampling steps without collapsing accuracy. Direct flow maps achieve lower error than fifty Euler steps at twenty-five times the speed (`lab02_video_self_forcing`).

---

## Persistent Three-Dimensional Point Coordinates Close Full-Orbit Camera Drift Tenfold

- Pure two-dimensional frame-by-frame video generators lack a shared three-dimensional coordinate frame and lose objects once they leave view.
- After a full 360-degree camera orbit, unanchored two-dimensional frame rollout accumulates `11.21 px` of loop-closure reprojection error.
- Persistent three-dimensional point anchors project every camera view from shared scene coordinates, holding loop-closure error to `1.02 px` (`10.96x` tighter).

![Comparison of two-dimensional frame drift and persistent three-dimensional point loop closure](assets/world_models_self_forcing_3d_25d.jpg)

- **Speaker Notes:** Without persistent three-dimensional coordinates, rotating around a room causes furniture to drift by more than eleven pixels. Anchoring rendering to shared three-dimensional points closes the 360-degree loop within roughly one pixel (`lab03_spatial_3d_loop_closure`).

---

## Decoupling Video Training From Direct Action Decoding Keeps Robots Stable Under Friction Drops

- Under a `0.45x` surface friction shift, a nominal direct policy incurs `0.1452` tracking cost.
- Pausing `810 ms` to generate a future video before issuing a motor command adds three ticks of control lag and spikes tracking cost to `2.062`.
- Keeping video supervision during offline training while decoding actions directly in `190 ms` at test time lowers tracking cost to `0.0162`.

![Robotic workbench under friction shift with fast direct action decoding](assets/world_models_wam_sim2real_25d.jpg)

- **Speaker Notes:** Video prediction teaches physical structure during offline training, but waiting 810 milliseconds to render video during live control destabilizes tracking on a low-friction surface. Direct 190-millisecond decoding keeps the arm locked on target (`lab04_wam_latency_sim2real`).

---

## Exact Probability Density Scoring Rejects Blurred Middles and Impossible Jumps

- When an obstacle splits valid paths left and right, squared-error predictors average both branches into an impossible path through the center.
- Exact probability density scoring using invertible coordinate mappings assigns `-0.562` log probability to a valid left or right branch.
- The blurred impossible middle drops to `-16.196` (a separation margin of `15.633`).
- An impossible teleport jump plunges to `-65.868`, blocking planners from exploiting physically invalid shortcuts.
- **Speaker Notes:** Exact probability scoring gives a planner a quantitative check against impossible states. Valid branches stay near zero, averaged middles score deeply negative, and sudden teleports are rejected immediately (`lab07_normalizing_flow_ood_likelihood`).

---

## Ranking World Models by Video Sharpness Throws Away Sixty-One Points of Task Completion

- Selecting a world model by visual video aesthetics picks a sharp two-dimensional renderer that achieves only `31.0%` closed-loop physical task success.
- Selecting by closed-loop physical utility picks a three-dimensional grounded action model that achieves `92.0%` task success.
- Trusting visual sharpness as a proxy for control discards `61.0` percentage points of physical task performance.
- **Deployment rule:** Grade control models on closed-loop physical task completion rather than visual sharpness scores.
- **Speaker Notes:** A video that looks crisp to human eyes can still violate contact mechanics and fail two-thirds of real robot tasks (`lab08_visual_proxy_vs_physics_eval`).

---

## Formal Theory, Scaling Labs, and Live Hardware Enforce Different Standards Across Five Domains

| Domain | Academic Theory | Industrial Research Labs | Production Hardware Reality |
| :--- | :--- | :--- | :--- |
| **Belief & State** | Exact Kalman filtering and state-space equations | Separation of renderer, simulator, and planner | Deterministic reset and step verification harnesses |
| **Compact State** | Action-predictive state beats pixel reconstruction | Self-supervised visual feature planning | Contact detail loss when state is over-compressed |
| **Video & Flow** | Autoregressive drift bounds and flow-map calculus | Self-fed video training and two-step sampling | High compute cost and drift past sixty seconds |
| **3D Geometry** | Projective geometry and loop-closure bounds | Persistent three-dimensional point and scene memory | Deformable and non-rigid objects remain difficult |
| **Robot Action** | Control-delay stability and friction-shift bounds | Video-pretrained direct action decoders | Sub-200 millisecond control budgets are mandatory |

- **Speaker Notes:** Comparing all three perspectives exposes the core gap: formal theory proves the physical limits, research labs scale architectures, and production robotics enforces strict latency and task-completion gates.

---

## Five Observable Falsification Tests Screen Out Unsafe World Models Before Hardware Deployment

- **Closed-loop noise check:** Disable live sensor updates and verify whether position error stays bounded when feedback returns (`lab05_kalman_belief_filter`).
- **Background distractor check:** Inject high-variance uncontrollable background motion and confirm controllable state recovery survives (`lab01_latent_jepa`).
- **Full-orbit loop-closure check:** Rotate the camera 360 degrees and measure pixel reprojection drift against the starting view (`lab03_spatial_3d_loop_closure`).
- **Latency-under-friction check:** Cut surface friction in half and verify control inference stays below 200 ms without oscillation (`lab04_wam_latency_sim2real`).
- **Closed-loop utility check:** Rank candidate models by physical task completion rate rather than visual video aesthetics (`lab08_visual_proxy_vs_physics_eval`).
- **Companion portal:** `index.html` (Portal) · `whitepaper.html` (Whitepaper) · `lectures.html` (Lectures) · `labs.html` (Verification Labs).
- **Speaker Notes:** Before putting any world model in charge of physical hardware, run these five falsification tests. Every script, lecture summary, and numerical verification ledger is available in the companion portal.
