# How World Models Predict Physical Action Without Fooling Themselves

**16-Slide Conference Keynote Deck — UPenn CIS 6280: World Models (Fall 2026, Jiatao Gu)**

> **Draft Status Notice:** `review_status: "draft_awaiting_meaning_review"` · `claims_allowed: false`. Every `[Lab Check]` figure is verified in `data/exports/lab-verification-results.json`. Every `[Published Paper]` claim is anchored to the 21 lecture PDFs (1,342 slides) and 35 cataloged syllabus readings.

---

## Slide 01 — Title: How World Models Predict Physical Action Without Fooling Themselves
**Kicker:** UPenn CIS 6280 Keynote · Zero Assumed Background · Draft Awaiting Human Review
- A plain-English, first-principles guide to all 20 lectures and 8 verified labs.
- **Key Numbers `[Lab Check]`:** `10.96x` tighter 3D loop closure · `25x` fewer generation steps · `+61.0` points saved from the visual proxy trap.
- **Speaker Notes:** Welcome everyone. You do not need any background in machine learning, robotics, or probability to follow this talk. We start from the five plain steps inside every world model and walk through eight verified experiments that show where current systems succeed and where they break.

---

## Slide 02 — Start Here: How a World Model Works (In 5 Plain Steps)
**Kicker:** Zero Prerequisites · The Core Physical Loop
1. **Read noisy sensors:** Cameras and joint encoders record partial, noisy measurements.
2. **Estimate hidden physical state:** Combine new readings with prior estimates to track position and speed.
3. **Predict next state given an action:** Compute how a chosen motor command changes the physical state.
4. **Check multiple candidate action plans:** Score several action sequences before moving hardware.
5. **Execute and correct with live measurements:** Act in the world, read fresh sensors, and fix state drift.

![Overview of the five-step world model pipeline](assets/world_models_overview_25d.jpg)
- **Speaker Notes:** Every world model in all 20 lectures executes these exact five steps. When a real system fails, one of these five steps broke: noisy sensing, cluttered state encoding, compounding forecast drift, slow action planning, or missing sensor feedback.

---

## Slide 03 — The Six Fundamental Limits Driving All 20 Lectures
**Kicker:** First-Principles Map · Lectures 01–19 + Special Topic
- **`information`:** Raw sensors hide velocity and probability branches (Labs 05 & 07).
- **`incentive_or_proxy_gap`:** Pretty pixels reward visual gloss over controllable state (Labs 01 & 08).
- **`boundary_constraint`:** Short planning horizons and 2D frames break physical continuity (Labs 06 & 03).
- **`feedback_or_delay`:** Models trained on clean inputs drift when fed their own outputs (Lab 02).
- **`waiting_or_movement`:** Waiting for slow video generation leaves hardware moving on stale commands (Lab 04).
- **`sample_support`:** Real friction and contact shifts fall outside recorded training data (Lab 04).
- **Speaker Notes:** Instead of memorizing dozens of paper names, map every design choice to one of six physical or mathematical limits. Each upcoming slide isolates one limit with a deterministic lab check.

---

## Slide 04 — Closed-Loop Belief Filtering Beats Raw Sensors and Blind Rollouts
**Kicker:** Lab 05 `[Lab Check]` · Lectures 01–04 · Limit: `information`
- Raw noisy sensors pass measurement jitter straight into motor commands: **`0.4507`** average position error.
- Blind open-loop prediction without sensor correction drifts severely: **`3.3985`** average position error.
- Closed-loop Kalman belief filtering blends dynamics prediction with live sensor updates: **`0.2208`** average position error.
- **Disproof Test:** When sensor noise and dynamics noise are both zero, filtering adds no benefit over raw sensing.
- **Speaker Notes:** Never trust a single sensor frame and never run a predictor blind. Blending the two signals cuts error by more than half compared to raw sensing and by more than 15 times compared to blind rollout.

---

## Slide 05 — Pixel Reconstruction Wastes Capacity on Background Noise
**Kicker:** Lab 01 `[Lab Check]` · Lectures 05–08 · Limit: `incentive_or_proxy_gap`
- Real scenes contain uncontrollable background variance **`18.61x`** larger than controllable robot variables.
- Pixel reconstruction spends its limited budget on background noise: captures **`0/2`** controllable dimensions (`1.0` squared error).
- Action-predictive compact state drops pixel decoding: captures **`2/2`** controllable dimensions (`0.0001` squared error).
- **Disproof Test:** In a clean scene with zero background distractors, pixel reconstruction recovers the controllable state.
- **Speaker Notes:** If you grade a student on memorizing wallpaper patterns, they will ignore the moving robot arm. Pixel reconstruction creates that exact misaligned incentive whenever background variance dominates the scene.

---

## Slide 06 — Compact State Prediction Tracks Only Controllable Variables
**Kicker:** Lectures 05–08 `[Published Paper]` · Architecture Shift
- **Step 1:** Encode the current camera frame into a small numeric state vector.
- **Step 2:** Feed that compact state and the proposed action into a forward dynamics predictor.
- **Step 3:** Score predicted state directly against the encoded future observation, skipping pixel decoding.
- **Why It Works:** Uncontrollable textures cannot be predicted from actions, so the encoder drops them automatically.
- **Speaker Notes:** Across self-supervised visual predictors, removing the pixel decoder prevents background noise from flooding the training gradients. The model keeps only the state variables that change when the robot acts.

---

## Slide 07 — Short-Sighted Planning Fails Without Learned Future Value
**Kicker:** Lab 06 Part 1 `[Lab Check]` · Lectures 09–10 · Limit: `boundary_constraint`
- A 2-step planner sees only immediate rewards and ignores payoffs at step 3 and beyond.
- Without a terminal value estimate, 2-step search picks inferior Plan A (**`5.0`** vs Plan B **`0.0`**).
- Adding a learned terminal value at step 2 flips the choice to optimal Plan B (**`8.1`** vs Plan A **`5.0`**).
- **Disproof Test:** If all rewards past step 2 are zero, removing the terminal value does not change the chosen plan.
- **Speaker Notes:** Cutting off a search tree at a fixed horizon creates a hard boundary error. Attaching a learned value estimate at the final step summarizes all remaining future payoffs without unrolling forever.

---

## Slide 08 — Pre-Trained Policies Cut Per-Step Search from 45,000 Steps to 1
**Kicker:** Lab 06 Part 2 `[Lab Check]` · Lectures 09–10 · Limit: `waiting_or_movement`
- Online multi-step trajectory search tests hundreds of candidate plans at every control tick: **`45,000`** simulated steps per tick.
- Training an action policy inside the learned world model compresses that search into fixed network weights.
- At deployment time, the pre-trained policy chooses an action in **`1`** forward step per tick.
- **Trade-off:** Online search adapts instantly to new goals; pre-trained policies win on real-time speed.
- **Speaker Notes:** Searching 45,000 simulated steps every fraction of a second is too slow for live robotics. Moving that search into offline training lets the deployed robot act in one fast forward pass.

---

## Slide 09 — Self-Fed Video Training Stops 50-Step Prediction Drift
**Kicker:** Lab 02 Part 1 `[Lab Check]` · Lectures 11–13 · Limit: `feedback_or_delay`
- Standard video training feeds clean ground-truth frames as history, leaving the model unprepared for its own errors.
- Over 50 generated frames, ground-truth history training drifts to **`4.2374`** error.
- Self-fed video training unrolls the model on its own outputs during training, cutting 50-step error to **`0.3806`**.
- **Disproof Test:** On single-step prediction from clean ground truth, self-fed training shows no advantage.
- **Speaker Notes:** Feeding clean history during training hides compounding error until deployment. Exposing the predictor to its own noisy outputs during training teaches it to pull drifting trajectories back on track.

---

## Slide 10 — Two-Step Flow Shortcuts Beat 50-Step Integration
**Kicker:** Lab 02 Part 2 `[Lab Check]` · Lecture 14 · Limit: `waiting_or_movement`
- Standard 50-step Euler integration reaches **`0.02`** error but requires 50 sequential neural evaluations per frame.
- Forcing plain Euler integration into 2 large steps breaks accuracy: **`0.5183`** error.
- A learned 2-step flow shortcut reaches **`0.0064`** error using **`25x`** fewer steps than 50-step Euler.
- **Causal Mechanism:** Direct flow shortcuts learn the curved path integral instead of taking straight tangent steps.
- **Speaker Notes:** Fast real-time video generation requires cutting the number of sampling steps without collapsing accuracy. Learning direct two-step flow maps achieves lower error than 50 small Euler steps at 25 times the speed.

---

## Slide 11 — Persistent 3D Points Fix 360-Degree Camera Drift
**Kicker:** Lab 03 `[Lab Check]` · Lectures 15–16 · Limit: `boundary_constraint`
- Pure 2D frame-by-frame video generators lack a shared 3D coordinate frame and forget objects behind the camera.
- After a 360-degree camera orbit, 2D frame rollout accumulates **`11.21 px`** of loop-closure error.
- Persistent 3D point anchors project every view from shared coordinates, holding loop-closure error to **`1.02 px`** (**`10.96x`** tighter).

![2D frame drift versus persistent 3D point loop closure](assets/world_models_self_forcing_3d_25d.jpg)
- **Speaker Notes:** Look at the left and right panels of Plate 2. Without persistent 3D coordinates, turning around in a room causes furniture to drift by over 11 pixels. Anchoring rendering to 3D points closes the 360-degree loop within 1 pixel.

---

## Slide 12 — Fast Direct Robot Action Beats Slow Video Generation
**Kicker:** Lab 04 `[Lab Check]` · Lectures 17–19 · Limits: `waiting_or_movement` & `sample_support`
- Under a **`0.45x`** surface friction shift, a nominal policy incurs **`0.1452`** tracking cost.
- Waiting **`810 ms`** to generate a future video before moving adds 3 ticks of lag and spikes cost to **`2.062`**.
- Decoupling video training from test-time **`190 ms`** direct action decoding cuts cost to **`0.0162`**.

![Robotic workbench under 0.45x friction shift with fast 190ms direct action loop](assets/world_models_wam_sim2real_25d.jpg)
- **Speaker Notes:** Video supervision helps a robot learn physical structure during training. Stopping the robot for 810 milliseconds to render video during live control destroys tracking on a slippery surface. Direct 190-millisecond decoding keeps the robot locked on target.

---

## Slide 13 — Exact Probability Checks Catch Blurred Middles and Impossible Jumps
**Kicker:** Lab 07 `[Lab Check]` · Special Topic · Limit: `information`
- When an obstacle splits valid paths left and right, squared-error predictors average them into an impossible middle.
- Exact probability density scoring rates a valid left or right branch at **`-0.562`**.
- The blurred impossible middle drops to **`-16.196`** (separation margin **`15.633`**).
- An impossible teleport jump plunges to **`-65.868`**, blocking planners from exploiting unrealistic shortcuts.
- **Speaker Notes:** Exact probability scoring gives a planner a built-in physical alarm. Valid branches score near zero, blurred averages score deeply negative, and impossible teleports are rejected immediately.

---

## Slide 14 — Pretty Video Scores Hide Physical Task Failure
**Kicker:** Lab 08 `[Lab Check]` · Evaluation Session · Limit: `incentive_or_proxy_gap`
- Selecting a world model by visual video aesthetics picks a glossy 2D renderer with **`31.0%`** closed-loop task success.
- Selecting by closed-loop physical utility picks a 3D grounded action model with **`92.0%`** task success.
- Trusting the visual beauty proxy throws away **`61.0`** percentage points of real physical performance.
- **Rule:** Never ship a control model evaluated only on visual sharpness scores.
- **Speaker Notes:** This is the single biggest trap in world-model evaluation today. A video that looks sharp to human eyes can still violate contact physics and fail two-thirds of real robot tasks.

---

## Slide 15 — Three-Lens Map: Academia, Industrial Labs, and Production Reality
**Kicker:** Field Synthesis `[Published Paper]` · 5 Themes · 20 Lectures · 35 Readings
| Theme | Academia Signal | Industrial Lab Signal | Production Reality |
| :--- | :--- | :--- | :--- |
| **Belief & State** | Exact Kalman filtering & state-space theory | Renderer vs. simulator vs. planner split | Deterministic reset/step test harnesses |
| **Compact Latent** | Action-predictive state beats pixel loss | Self-supervised visual feature planning | Contact detail loss if overly compressed |
| **Video & Flow** | Autoregressive drift & flow-map math | Self-fed video & 2-step fast sampling | High GPU cost & drift past 60 seconds |
| **3D Geometry** | Projective geometry & loop-closure bounds | Persistent 3D point & 4D scene memory | Dynamic non-rigid objects remain hard |
| **Robot Action** | Control delay & friction shift bounds | Video-pretrained direct action models | Sub-200 ms control budgets are mandatory |
- **Speaker Notes:** Reading all three lenses together reveals the real gap. Academia proves the exact limits, industrial labs scale the architectures, and production robotics enforces strict latency and physical success gates.

---

## Slide 16 — Five Disproof Tests Before Deploying Any World Model
**Kicker:** Closing Checklist · Draft Awaiting Human Review
1. **Closed-loop sensor check:** Verify position error stays bounded when live measurements correct drift (Lab 05).
2. **Distractor invariance check:** Inject high-variance background noise and confirm controllable state survives (Lab 01).
3. **360-degree loop-closure check:** Rotate the camera in a full circle and measure reprojection pixel error (Lab 03).
4. **Latency-under-friction check:** Halve surface friction and verify control latency stays below 200 ms (Lab 04).
5. **Closed-loop utility check:** Rank models by physical task success, never by video beauty alone (Lab 08).
- **Explore Further:** `index.html` (Portal) · `whitepaper.html` (Full Whitepaper) · `lectures.html` (20 Lecture Briefs) · `labs.html` (8 Verified Labs).
- **Speaker Notes:** Before trusting any world model on real hardware, run these five disproof tests. All code, lecture briefs, and verified lab numbers are linked in the companion research portal.
