# World Models and Physical AI from First Principles — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** UPenn CIS 6280 + Meta Video Prediction + NVIDIA Cosmos + DeepMind Genie

---

## Slide 01 · World Models and Physical AI from First Principles

*Photorealistic Video Generators Fail Real Robots Because Pixels Waste Capacity and Latency Breaks Control*

---

## Slide 02 · Five Plain Steps Explain How World Models Predict Action and Physics

*Physical world models succeed when they track compact movable objects, anchor scenes in 3D space, run fast enough for real control, and pass live physical tests.*

**Why-Question:** Why does generating lifelike video clips often fail completely when a robot tries to use that video model to move real objects?

- **What happens:** An action-aware world model maps camera views and robot actions into compact physical next states checked by live sensors.
- **Why it works:** Spending model capacity on movable physical objects instead of background pixels yields fast, accurate predictions for real control.
- **Why it breaks:** Grading a world model by glossy video beauty rewards sharp textures while hiding severe physical control mistakes.
- **Disproof test:** Ask a beginner to read these five steps and predict why a glossy 2D video generator loses badly to a compact 3D model on robot tasks.
- **Evidence:** Robotics and world-model studies consistently separate video rendering beauty from real closed-loop physical control success.
- **Takeaway:** Predict compact movable physical states — not raw pixels — and grade every world model strictly on real closed-loop control.

<!-- Speaker Notes: Separate movie-making from physical intelligence right away — robot world models are judged by real action success, never frame beauty. -->

---

## Slide 03 · Predicting Compact Object States Beats Reconstructing Every Background Pixel

*Matching every camera pixel wastes model capacity on irrelevant background motion; compact predictive models track only the physical objects actions actually move.*

**Why-Question:** Why does forcing a world model to redraw every camera pixel cause it to ignore the exact physical objects a robot needs to control?

- **What happens:** An action-aware encoder predicts future compact object summaries directly instead of redrawing raw high-detail camera pixels.
- **Why it works:** Predicting in compact state space drops uncontrollable background clutter and concentrates capacity on action-driven physics.
- **Why it breaks:** Pixel redrawing scores visual similarity across every background pixel instead of tracking controllable object accuracy.
- **Disproof test:** Add heavy moving background clutter to a controllable robot task and compare planning accuracy for pixel redrawing versus compact state prediction.
- **Evidence:** Meta's video-prediction studies proved compact action-aware state prediction beats pixel redrawing on physical planning under visual clutter.
- **Takeaway:** Train physical world models to predict action-driven compact object states, never raw pixel redrawing.

<!-- Speaker Notes: Stop redrawing blowing leaves — track only the movable physical state your actions actually change. -->

---

## Slide 04 · Training on Self-Generated Frames and Few-Step Jumps Stops Long Video Drift

*Training only on clean real frames leaves video predictors helpless once their own frames drift slightly; self-fed training and straight few-step maps stabilize long runs at real-time speed.*

**Why-Question:** Why do step-by-step video world models look sharp on frame three and then melt into blurry chaos fifty frames later?

- **What happens:** Training on self-generated frames removes exposure mismatch, while straight flow maps compress slow multi-step generation into a few direct jumps.
- **Why it works:** Matching training rollouts to real test-time self-feedback stops snowballed drift, and direct jumps remove slow sampling loops.
- **Why it breaks:** Training only on clean real histories leaves step-by-step models helpless once their own outputs drift slightly.
- **Disproof test:** Compare fifty-frame rollout steadiness under clean-history training versus self-fed training, and compare fifty-step generation against two-step flow maps.
- **Evidence:** Self-forcing rollout training and flow-map distillation studies show sharp drops in long-video drift alongside real-time interactive frame rates.
- **Takeaway:** Train step-by-step world models on their own rollouts, and compress slow sampling into few-step straight jumps.

<!-- Speaker Notes: Real-time interactive world models need both halves: self-fed training for steadiness and few-step jumps for speed. -->

---

## Slide 05 · Persistent 3D Point Anchors Keep Room Geometry Steady Across Full Circle Turns

*Unanchored 2D video predictors forget furniture and walls the instant a camera turns away; pinning scenes to shared 3D coordinates keeps every object in place.*

**Why-Question:** Why does a 2D video world model forget what a room looked like the moment a camera turns in a full circle and looks back?

- **What happens:** The world model keeps persistent 3D point anchors and draws views from shared 3D geometry instead of chaining unanchored 2D frames.
- **Why it works:** Fixed 3D coordinates enforce solid geometric permanence across full camera turns and long revisits.
- **Why it breaks:** Unanchored 2D frame chains break real 3D geometry and cannot keep objects steady across full circle turns.
- **Disproof test:** Pan a camera 360 degrees back to its start and measure alignment drift for unanchored 2D video versus persistent 3D anchors.
- **Evidence:** 3D-grounded spatial world models confirm explicit 3D point memory eliminates the full-circle room drift seen in 2D video predictors.
- **Takeaway:** Anchor spatial world models in persistent 3D geometry so rooms stay steady whenever cameras turn and return.

<!-- Speaker Notes: Without shared 3D anchors, a video world model forgets the room right behind its back. -->

---

## Slide 06 · Fast Direct Action Decoding Beats Slow Video Imagination in Live Robot Control

*Physical objects keep moving while a model renders video; using world models offline during training while running fast direct motor commands keeps live robots steady.*

**Why-Question:** Why does pausing a physical robot for nearly a second to imagine future video clips make its real-world control much worse?

- **What happens:** World-model dynamics shape representations during training, while live control runs fast direct motor commands inside tight control ticks.
- **Why it works:** Removing slow imagination pauses keeps live robot commands lined up with fast physical contact and friction shifts.
- **Why it breaks:** Any imagination pause slower than real physical motion destabilizes closed-loop robot control.
- **Disproof test:** Compare robot tracking steadiness under sudden surface friction changes for slow video-imagination control versus fast direct decoding.
- **Evidence:** Fast world-action robotics studies show pausing live ticks to render imagined video hurts tracking under contact shifts unless direct decoding is decoupled.
- **Takeaway:** Never stall a live robot control loop for slow video imagination; use world models to train fast direct controllers.

<!-- Speaker Notes: In physical robotics, speed is stability — never pause a live motor loop to watch an imagined movie. -->

---

## Slide 07 · Closed-Loop Sensor Filtering Beats Both Raw Noisy Sensors and Open-Loop Simulators

*Running a physics model open-loop drifts away unchecked while raw sensors jitter; closed-loop filtering blends dynamics predictions with live measurements weighted by real noise.*

**Why-Question:** Why does blending an imperfect physical model with noisy live sensors beat trusting either the simulator or the sensors alone?

- **What happens:** A closed-loop filter alternates dynamics prediction with live sensor correction, weighting each update by its measured noise level.
- **Why it works:** Live sensor resets cancel open-loop drift while dynamics predictions smooth away raw sensor jitter together.
- **Why it breaks:** Dropping live sensor updates causes unbounded open-loop drift, while ignoring dynamics leaves raw sensor noise unfiltered.
- **Disproof test:** Compare position tracking error across open-loop rollout, raw noisy sensors, and closed-loop Kalman filtering on the same motion path.
- **Evidence:** Six decades of aerospace and robotics tracking prove closed-loop Kalman filtering strictly beats both open-loop rollout and raw sensing alone.
- **Takeaway:** Always run world models inside a closed-loop sensor filter anchored nonstop by live physical readings.

<!-- Speaker Notes: Neither the model alone nor the raw sensor alone beats closed-loop fusion. -->

---

## Slide 08 · Terminal Value Estimates and Pre-Trained Policies Cure Short-Sighted Planning

*Short look-ahead windows miss big rewards and cliffs right past the cutoff; terminal value estimates restore foresight, and pre-trained imagined policies remove slow test-time search.*

**Why-Question:** Why does a short-horizon planner pick small immediate rewards over bigger delayed gains, and why is live search too slow for fast robots?

- **What happens:** A terminal value estimate scores future payoffs past the planning cutoff, and offline imagined policy training replaces heavy live search with one fast pass.
- **Why it works:** Terminal value restores long-range foresight without long rollouts, while pre-trained policies eliminate massive test-time search lag.
- **Why it breaks:** Cutting off a finite planning window with no terminal value estimate blinds the planner to delayed rewards and hazards.
- **Disproof test:** Compare short-window planning with and without terminal value estimates on a delayed-reward task, and compare live search time against a pre-trained policy.
- **Evidence:** Modern model-based control methods (such as Dreamer) established terminal value estimates and pre-trained imagined policies as the standard fix for short-sightedness and search lag.
- **Takeaway:** Always attach a terminal value estimate to short-horizon planning and bake heavy search into fast test-time policies.

<!-- Speaker Notes: Terminal values cure short-sightedness, and pre-trained policies turn heavy live search into one fast pass. -->

---

## Slide 09 · Exact Odds Models Block Blurry Averages and Impossible Planner Cheats

*Simple average-error predictors blur two valid physical futures into an impossible middle; exact probability models preserve sharp branches and veto impossible teleports.*

**Why-Question:** Why do simple average-error predictors blur two valid physical futures into an impossible middle, and how do exact odds models block made-up plans?

- **What happens:** Exact likelihood world models score probability density on every next state, separating real split branches from impossible moves.
- **Why it works:** Exact odds preserve sharp branching futures and give planners a clean score to reject made-up physics exploits.
- **Why it breaks:** Simple average-error models collapse split physical futures into invalid blurry middles and cannot flag impossible teleports.
- **Disproof test:** Compare probability scores assigned to valid left-or-right branches, blurry middles, and impossible teleports under an exact odds model.
- **Evidence:** Exact-likelihood normalizing-flow world models stop planner exploitation by flagging out-of-distribution jumps explicitly.
- **Takeaway:** Use exact likelihood or branching density models so planners keep real futures sharp and reject impossible physics.

<!-- Speaker Notes: Exact odds give a planner a clean veto against blurry middles and impossible teleporting exploits. -->

---

## Slide 10 · Grading World Models by Video Beauty Picks the Wrong Model for Real Robots

*Video beauty scores reward crisp textures and smooth lighting while ignoring gravity, 3D permanence, and control speed — picking glossy video renderers that fail live robot tasks.*

**Why-Question:** Why do visual video-quality scores routinely pick the wrong world model for real robotics and physical AI?

- **What happens:** World models are tested directly inside closed-loop physical control tasks instead of ranked by passive video beauty scores.
- **Why it works:** Closed-loop control checks geometry, speed, contact forces, and action cause-and-effect all at once under live feedback.
- **Why it breaks:** Chasing visual beauty scores rewards movie rendering while ignoring the physics and speed needed for real action.
- **Disproof test:** Rank candidate world models by passive video beauty versus closed-loop robot task success and compare which model wins.
- **Evidence:** Embodied robotics benchmarks consistently show passive video beauty scores correlate poorly with closed-loop physical manipulation success.
- **Takeaway:** Never pick a physical world model from video beauty scores alone — test strictly on closed-loop physical task success.

<!-- Speaker Notes: Pretty video demos hide broken physics — always grade a world model inside a live closed control loop. -->

---

## Slide 11 · Compact 3D State Predictors Grounded in Live Sensors Will Power Physical AI Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, real robots and factory machines will run on compact 3D state predictors with fast direct control rather than heavy pixel video generators.*

**Why-Question:** Why will compact 3D state world models beat giant pixel-generating video models for real physical robotics over the next five years?

- **What happens:** Production physical AI pairs 3D-anchored state predictors, self-fed rollout training, live sensor filters, and fast direct motor decoding.
- **Why it works:** Predicting compact physical state inside live control ticks satisfies both geometric permanence and hardware speed limits together.
- **Why it breaks:** Any world model slower than real physical motion or cut off from live sensors breaks on real hardware.
- **Disproof test:** Compare live robot task success, control speed, and battery draw over a year between pixel video planners and 3D state fast controllers.
- **Evidence:** [3-5 Year Outlook] Grounded in compact video-prediction, 3D spatial grounding, and fast direct world-action robotics trends.
- **Takeaway:** Build physical world models around compact 3D state, live sensor resets, and fast direct control — leave pixel movies for demos.

<!-- Speaker Notes: Compact 3D state, live sensor grounding, and fast direct control will win the physical world through 2031. -->
