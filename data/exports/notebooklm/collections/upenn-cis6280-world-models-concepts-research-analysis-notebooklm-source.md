# upenn-cis6280-world-models-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 22

## Source: `analysis/survey/syllabus-and-resources-survey.md`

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
| 2 | Trajectory Distributions, One-Step vs. Rollout Objectives & Compounding Error | L2, L3 | `feedback_or_delay` | Models tra

## Source: `analysis/why-ladder/INDEX.md`

# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 20
- **Review status:** `draft_awaiting_meaning_review` (20)
- **Fundamental limits:** `information` (5), `feedback_or_delay` (4), `boundary_constraint` (3), `incentive_or_proxy_gap` (3), `waiting_or_movement` (3), `sample_support` (2)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (20)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| World Models: Learning an Internal Simulator to Act and Reason | [l01-world-models-overview.md](l01-world-models-overview.md) | `feedback_or_delay` | `raw-material/extracted/lecture-01-world-models-overview.txt` | `draft_awaiting_meaning_review` |
| Probabilistic World Models: From Historical Roots to Latent Transitions | [l02-probabilistic-formulation-rollouts.md](l02-probabilistic-formulation-rollouts.md) | `information` | `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt` | `draft_awaiting_meaning_review` |
| Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap | [l03-environments-simulators-rollouts.md](l03-environments-simulators-rollouts.md) | `boundary_constraint` | `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt` | `draft_awaiting_meaning_review` |
| State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues | [l04-state-space-models-belief-inference.md](l04-state-space-models-belief-inference.md) | `information` | `raw-material/extracted/lecture-04-state-space-models.txt` | `draft_awaiting_meaning_review` |
| Self-Supervised Representations I: Learning Visual Structure Without Labels | [l05-self-supervised-representations-i.md](l05-self-supervised-representations-i.md) | `sample_support` | `raw-material/extracted/lecture-05-representation-learning-i.txt` | `draft_awaiting_meaning_review` |
| Self-Supervised Representations II: JEPA and Masked Latent Prediction | [l06-jepa-masked-latent-prediction.md](l06-jepa-masked-latent-prediction.md) | `incentive_or_proxy_gap` | `raw-material/extracted/lecture-06-representation-learning-ii.txt` | `draft_awaiting_meaning_review` |
| Generative Models I: VAEs, GANs, and Latent Image Generation | [l07-vaes-gans-latent-generative.md](l07-vaes-gans-latent-generative.md) | `information` | `raw-material/extracted/lecture-07-generative-models-i.txt` | `draft_awaiting_meaning_review` |
| Latent World Models: RSSM, PlaNet, and Compact Imagined Rollouts | [l08-latent-world-models-rssm.md](l08-latent-world-models-rssm.md) | `feedback_or_delay` | `raw-material/extracted/lecture-08-latent-world-models.txt` | `draft_awaiting_meaning_review` |
| Planning and Control with World Models: MPC, CEM, and MPPI | [l09-planning-control-mpc-cem-mppi.md](l09-planning-control-mpc-cem-mppi.md) | `waiting_or_movement` | `raw-material/extracted/lecture-09-planning-control-world-models.txt` | `draft_awaiting_meaning_review` |
| Policy and Value Learning in World Models: Dreamer and Actor-Critic Imagination | [l10-policy-value-learning-dreamer.md](l10-policy-value-learning-dreamer.md) | `boundary_constraint` | `raw-material/extracted/lecture-10-policy-value-world-models.txt` | `draft_awaiting_meaning_review` |
| From Dreamer Latent Rollouts to Diffusion and Flow Matching World Models | [l11-dreamer-diffusion-flow-matching.md](l11-dreamer-diffusion-flow-matching.md) | `waiting_or_movement` | `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt` | `draft_awaiting_meaning_review` |
| Video Diffusion Models, Diffusion Transformers, and Guidance | [l12-video-diffusion-dit-guidance.md](l12-video-diffusion-dit-guidance.md) | `boundary_constraint` | `raw-material/extracted/lecture-12-video-diffusion-models.txt` | `draft_awaiting_meaning_review` |
| Video World Models, Diffusion Forcing, and Fast Sampling | [l13-video-world-models-diffusion-forcing.md](l13-video-world-models-diffusion-forcing.md) | `feedback_or_delay` | `raw-material/extracted/lecture-13-video-world-models-fast-sampling.txt` | `draft_awaiting_meaning_review` |
| Fast Sampling, Self Forcing, and Interactive Video World Models | [l14-fast-sampling-self-forcing-interactive.md](l14-fast-sampling-self-forcing-interactive.md) | `information` | `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt` | `draft_awaiting_meani

## Source: `analysis/why-ladder/l01-world-models-overview.md`

# World Models: Learning an Internal Simulator to Act and Reason

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l01-world-models-overview`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-01-world-models-overview.txt`
- **SHA-256:** `6dfaecd7ec96dd1a2408e7d245c205f9ef96b026ac6bcbeb580b490a7a0e372e`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of mapping the current scene directly to a fixed reaction through fast trial-and-error feedback (as in Rodney Brooks's reactive robots), a world model separates predicting action consequences from choosing actions, linking learned state representation, action-conditioned future prediction, and closed-loop interaction.
2. **Why it helps:** Separating consequence prediction from action selection lets an agent test candidate moves internally before touching the world, reusing learned physical cause-and-effect when a goal or constraint changes instead of relearning a brand-new response for every scene-goal-constraint combination.
3. **Why that matters (`feedback_or_delay` limit):** In physical tasks like grabbing a cup behind a block tower, real-world feedback arrives only after contact and collapse; once the tower falls, feedback can inform a later attempt but cannot undo the damage of the current one.
4. **Simple picture:** Before reaching across a crowded table for a mug behind a tall stack of glasses, you picture your arm bumping the stack and decide to slide the glasses aside first instead of waiting to hear shattering glass.
5. **Disproof test:** Place an agent in novel arrangements of familiar objects where the goal or safety constraint changes on every trial and mistakes are irreversible; if a purely reactive controller with no internal consequence prediction matches the world-model agent's first-attempt success without extra physical trials, the explanation fails.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `picture`, `consequence`, `rehearse`, `feedback`, `mistake`
- **Question & purpose:** Why does a robot or software helper need an inner picture of what happens next instead of just reacting to what it sees right now?
- **Plain answer:** Reacting only to what you see right now works when a mistake is cheap and feedback comes back right away. In the real world, feedback often arrives too late. By the time a robot feels a block tower tip over, the crash has already happened. An inner model builds a working picture of the scene from past and present views. It uses that picture to rehearse each possible move and check its consequence before acting. When the goal changes, the helper keeps its picture of cause and effect and simply picks a new move.
- **Answer-changing condition:** If the task never changes, feedback arrives instantly, and every mistake can be undone for free, fast reaction without inner rehearsal is enough.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A chess player does not need to physically move a queen onto a threatened square and lose it just to learn the move is bad; the player keeps a mental picture of the board, rehearses candidate moves ahead of time, and updates the picture after the opponent replies.
- **What the analogy does NOT preserve:** In chess, the entire board state is fully visible and every rule is exact and deterministic, whereas a physical world model faces hidden motion, blocked camera views, and uncertain outcomes where the same push can leave a tower standing or knock it left or right.
- **Unfamiliar transfer puzzle:** A warehouse drone must carry a fragile crate through a newly rearranged aisle where a hanging cable blocks the usual path. Should engineers rely on a fast reactive reflex trained on old aisles, or give the drone an inner model that predicts what happens if it flies under, around, or nudges the cable?
- **Same mechanism:** Just like the cup-and-tower task, real contact with the cable gives feedback only after the crate is snagged or dropped, so anticipating consequences before committing removes the delayed-feedback bottleneck.

### Transfer Rubric

- **Strong:** Explains that the rearranged aisle creates a new scene-constraint combination where physical feedback arrives only after an irreversible snag, so predicting action consequences before moving lets the drone reuse known cause-and-effect safely.
- 

## Source: `analysis/why-ladder/l02-probabilistic-formulation-rollouts.md`

# Probabilistic World Models: From Historical Roots to Latent Transitions

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l02-probabilistic-formulation-rollouts`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt`
- **SHA-256:** `1f83531bd4cbdfd6f1270b1e1416fc3ebf66f6c6dc12c22ed61aa2835bc65029`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Modern world modeling converges five historical lineages (cognitive surrogates, cybernetic feedback/state estimation, symbolic operators and system identification, imagined RL rollouts, and deep latent/generative models) into a unified probabilistic formulation that encodes past observations and actions into a compact latent state z_t = E_theta(h_t) and outputs a conditional probability distribution p_theta(Y_{t+1:t+H} | z_t, a_{t:t+H-1}) trained by minimizing negative log-likelihood.
2. **Why it helps:** Outputting a probability distribution over future targets instead of a single deterministic point prediction lets the model assign probability mass to every outcome consistent with hidden physical factors like unknown friction, mass, or contact, rather than collapsing to an implausible average.
3. **Why that matters (`information` limit):** Any finite history of camera frames and past commands omits unmeasured physical details (hidden velocity, friction, occlusion, or exact contact), creating an irreducible information gap where the same visible history and same action can genuinely lead to several different futures.
4. **Simple picture:** When you slide a puck across an unfamiliar wooden table with the exact same push, hidden rough spots mean it might stick early, glide halfway, or slide far; a useful forecast gives odds across those outcomes instead of betting everything on one spot.
5. **Disproof test:** Test a deterministic point-prediction model against a conditional probability model on repeated pushes of identical visible block towers with unmeasured surface friction; if the point predictor captures the true spread of stick, slide, and topple outcomes with equal log-likelihood on held-out trials, the probabilistic formulation is unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `history`, `hidden`, `odds`, `outcome`, `summary`
- **Question & purpose:** When you know the past views and pick a push, why should a world model give odds over several futures instead of guessing one single answer?
- **Plain answer:** A single snapshot never shows everything about a scene. Hidden details like surface grip, object weight, or motion outside the view still shape what happens next. Because those details are hidden, the exact same history and the exact same push can lead to different outcomes. A block might stick, slide a little, or tip over. A world model compresses past views and past moves into a short working summary. It then outputs odds over the possible futures instead of forcing one single guess.
- **Answer-changing condition:** If every hidden detail of the world were fully measured and the rules had zero randomness, a single exact prediction would replace odds over futures.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A weather forecaster looks at past radar maps and reports a seventy percent chance of rain and a thirty percent chance of dry skies because small unmeasured shifts in wind and moisture leave both outcomes genuinely possible.
- **What the analogy does NOT preserve:** A standard weather forecast only watches nature unfold without intervening, whereas a controllable world model also conditions its odds on a candidate action so different pushes produce different future odds from the same starting summary.
- **Unfamiliar transfer puzzle:** A delivery truck planner must predict arrival times down a busy city corridor where traffic lights and double-parked vans are not fully visible on the map. Should the planner predict one average arrival minute or a spread of odds for each candidate route?
- **Same mechanism:** Hidden street conditions leave missing information in the map history, so the same chosen route can yield distinct fast or delayed outcomes that a single average hides.

### Transfer Rubric

- **Strong:** Identifies that unmeasured street factors create an information gap where one r

## Source: `analysis/why-ladder/l03-environments-simulators-rollouts.md`

# Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l03-environments-simulators-rollouts`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt`
- **SHA-256:** `3dad7706e803d256f27cf219c9a5bda53e7ea1a5c17f84e7bc5df8ae95b080e0`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** An executable physics simulator (demonstrated via PushT in Gymnasium and Pymunk) turns each high-level policy action into a multi-stage transition pipeline—relative target conversion, K=10 physics substeps per 100 ms control interval, PD feedback control, semi-implicit Euler integration, broad/narrow contact detection, normal/friction impulse resolution, and multi-pass contact solver iterations—making experience repeatable, branchable, and parallelizable while exposing the exact structural sources of the sim-to-real gap.
2. **Why it helps:** Inspecting every link inside env.step(action) reveals exactly which physical assumption—missing compliance, uncalibrated mass/friction, 50-100 ms loop delay, finite step size, or a sharp contact mode boundary between sliding and sticking—causes a simulated rollout to diverge from physical reality, guiding targeted hybrid fixes instead of blind tuning.
3. **Why that matters (`boundary_constraint` limit):** A rigid-body simulator is an exact oracle only for its specified equations; changing numerical parameter values cannot create a physical mechanism missing from its model form, and finite time steps or solver passes can flip which contact mode activates at a boundary.
4. **Simple picture:** A crisp wind-tunnel scale model of a paper airplane lets you test a hundred wing folds in minutes, but if the model treats paper as stiff metal, no amount of tweaking weight numbers will reproduce a wing bending in a real gust.
5. **Disproof test:** Take a real pushing task with compliant rubber contact and 80 ms actuator latency; if tuning only rigid-body mass and friction parameters in a zero-delay Pymunk simulator eliminates rollout divergence across off-center pushes without adding delay or compliance, the model-form boundary claim is disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `rules`, `step`, `contact`, `delay`, `gap`
- **Question & purpose:** If a physics simulator runs the laws of motion fast and cleanly on a computer, why do plans trained inside it still fail on a real robot?
- **Plain answer:** A physics simulator is a world built from chosen rules, not a copy of reality. Each time a helper picks a move, the engine breaks that move into tiny time steps. It checks where shapes touch, computes a brief push at each contact, and updates spin and speed. Even tiny gaps between those rules and real life grow over a rollout. Real parts bend, real commands suffer delay, and a tiny shift in contact can flip sliding into sticking. Tweaking numbers inside rigid rules cannot add missing physics.
- **Answer-changing condition:** If the simulator itself is the final target world, such as a pure video game or software testbed, there is no real-world gap and simulated rollouts suffice.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Practicing parallel parking in a driving video game lets you reset and try fifty angles safely, yet the real car feels different because real tires flex, steering lags slightly, and wet pavement changes grip abruptly.
- **What the analogy does NOT preserve:** A human driver naturally adapts on the fly to tire flex and steering lag using broad prior experience, whereas a policy trained strictly in simulation can actively exploit tiny numerical bugs or contact solver artifacts that do not exist in physical reality.
- **Unfamiliar transfer puzzle:** An aerospace team calibrates a drone landing simulator by dropping the drone straight down onto a flat pad until simulated and real bounce heights match. When they deploy the landing policy in crosswinds with tilted landings, the real drone flips over. Why did matching the vertical drop fail to close the gap?
- **Same mechanism:** Just as a single center push in PushT fails to separate mass, friction, and damping or expose off-center rotation and contact mode flips, a pure vertical drop neither excites lateral friction/spin pa

## Source: `analysis/why-ladder/l04-state-space-models-belief-inference.md`

# State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l04-state-space-models-belief-inference`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-04-state-space-models.txt`
- **SHA-256:** `5cbd543f906800e104f4aaaea1d145b5d5ce2b1b0369c1f747736579685f8d3b`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** A State-Space Model (SSM) explicitly separates the hidden Markov world state s_t from noisy observations o_t via three probability laws—initial p(s_0), transition p(s_{t+1} | s_t, a_t), and observation p(o_t | s_t)—and maintains a recursive posterior belief p(s_t | h_t) updated by alternating dynamics prediction and Bayesian sensor correction (exact Kalman filtering for LGSSMs and finite-sum filtering for HMMs).
2. **Why it helps:** Tracking both the estimated state mean and its full uncertainty covariance (especially the off-diagonal cross-covariance between observed and hidden variables) lets a single noisy position reading update an unmeasured variable like velocity, while preventing the estimator from over-trusting either a noisy sensor or a drifting prediction.
3. **Why that matters (`information` limit):** A single sensor reading leaves hidden state variables structurally underdetermined (one position measurement fits every possible velocity), so only fusing temporal dynamics with sequential noisy observations overcomes the partial-information limit when the system is observable.
4. **Simple picture:** Tracking a ship in thick fog with only brief radar blips of its location works because comparing where the blip landed against where your speed guess predicted lets you correct both its location and its hidden speed at the same time.
5. **Disproof test:** Take a 1D moving object whose sensor reports only noisy position; if setting the position-velocity cross-covariance to zero or discarding past observations estimates velocity and future position just as accurately as the full Kalman predict-correct recursion, the belief-inference mechanism is disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `hidden`, `clue`, `guess`, `surprise`, `spread`
- **Question & purpose:** How can an agent keep track of hidden motion like speed when its sensor only gives noisy clues about position?
- **Plain answer:** One noisy clue about where an object sits cannot tell you how fast it is moving. To track hidden motion, an agent keeps both a best guess and a spread showing how unsure it is. After each move, it uses its motion rules to predict the next spot and grow the spread. When a new clue arrives, the gap between the clue and the prediction is a surprise. Because position and speed move together over time, that single position surprise updates both the guessed position and the hidden speed, shrinking the spread.
- **Answer-changing condition:** If the hidden variable never affects any future sensor reading, no sequence of clues can ever reveal it, and if the dynamics split into separate branches, one single bell-shaped spread can land between them.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** You try to follow a runner on a misty track by glancing at the stopwatch only when they pass each corner; if they arrive earlier than expected, you update both where they are now and your estimate of their hidden running pace.
- **What the analogy does NOT preserve:** In the linear-Gaussian Kalman filter, the motion and sensor rules are strictly linear and the uncertainty spread stays a single symmetric bell shape, whereas real camera images depend nonlinearly on lighting and occlusion and real contacts can split future paths into multiple separate branches.
- **Unfamiliar transfer puzzle:** A battery management chip can only measure noisy terminal voltage every second, not the hidden internal temperature or true charge level directly. How can the chip track hidden charge and temperature over time, and what happens if voltage is completely unaffected by temperature?
- **Same mechanism:** Just as position measurements reveal hidden velocity through coupled dynamics over multiple steps, sequential voltage readings reveal hidden charge and temperature only if those hidden variables leave a coupled trace in future voltage (observability).

### Transfer Rubric

- **St

## Source: `analysis/why-ladder/l05-self-supervised-representations-i.md`

# Self-Supervised Representations I: Learning Visual Structure Without Labels

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l05-self-supervised-representations-i`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-05-representation-learning-i.txt`
- **SHA-256:** `7210f056d916da5d4afedab8a7da824be9ef8bc7713da4b173a053471053c630`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of requiring human category labels or task rewards for every video frame, self-supervised representation learning constructs training targets directly from unlabeled data—either by altering or hiding parts of an image and predicting the original content or structure (RotNet, Jigsaw, DAE, MAE, AIM, AIMv2) or by pairing two augmented views of the same example and distinguishing them from competing negatives (SimCLR, CLIP, SigLIP)—then evaluates frozen features with linear or attentive probes.
2. **Why it helps:** Hiding a large portion of an image or distorting two crops of the same scene removes trivial copying shortcuts (such as matching adjacent tile edges or raw color histograms), forcing the encoder to extract geometric, part-layout, and object-level cues that predict missing regions or identify matching views across distortions.
3. **Why that matters (`sample_support` limit):** World models need dense spatial details—object pose, contact points, occlusion, and motion—across huge streams of experience where manually labeling every variable in every frame is prohibitively costly and sparse rewards cover only one narrow task. Self-supervised targets turn raw unlabeled observations into abundant training supervision.
4. **Simple picture:** Imagine learning how a bicycle is built without a textbook: you cover three-quarters of a photo with sticky notes and sketch the missing pieces from the visible wheel and handlebar, or you shuffle two differently lit snapshots of the same bike into a pile of other bikes and practice spotting which two show the same machine.
5. **Disproof test:** Freeze an encoder trained with a chosen self-supervised task (such as MAE or SimCLR) and fit a matched linear or attentive readout on unseen PushT or robot contact scenes: if removing a shortcut (like adding a gap between Jigsaw tiles or jittering crop colors) lowers downstream detection or pose readout instead of raising it, or if the frozen features cannot separate left-stem from right-crossbar contact any better than raw pixels, the chosen pretext task is not capturing the needed spatial structure.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `clues`, `hiding`, `shortcut`, `matching`, `detail`
- **Question & purpose:** How can a system learn useful visual descriptions of where objects are and how they sit when nobody labels every picture?
- **Plain answer:** You turn the unlabeled picture itself into a quiz. One way is hiding part of the scene so the learner must use visible clues to fill in the missing detail. Another way is showing two altered views of the same scene and asking which two belong together by matching them against other pictures. Both quizzes only teach useful structure when you block every easy shortcut. If the learner can cheat by copying nearby edges or matching plain color tint, it never learns real shape or layout.
- **Answer-changing condition:** If the quiz hides too little, simple copying works; if it hides too much, only blind guessing remains. It also fails if the quiz deletes a detail a later job needs, such as color for a traffic light or angle for a robot push.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Studying for a geography test by covering most of a map and naming the hidden towns from the rivers and roads that remain, rather than staring at the full labeled map.
- **What the analogy does NOT preserve:** A student studying a map already knows which towns and roads matter for the exam, whereas a visual reconstruction loss weights every hidden patch equally and can spend capacity on irrelevant background texture rather than a tiny robot contact point; likewise, view matching can accidentally push apart two nearly identical frames from the same video because they carry different IDs.
- **Unfamiliar transfer puzzle:** An audio engineer has thousands of hours of unlabeled factory-machine recordings and wants features that sp

## Source: `analysis/why-ladder/l06-jepa-masked-latent-prediction.md`

# Self-Supervised Representations II: JEPA and Masked Latent Prediction

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l06-jepa-masked-latent-prediction`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-06-representation-learning-ii.txt`
- **SHA-256:** `5cf14b5078b0a8caeadd31fba49bc8d2bbdbfe46bb251f491969ee191e12952d`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of predicting raw missing pixels or comparing against large pools of negative pairs, learned-target methods (JEPA, DINO, BYOL, data2vec, I-JEPA, V-JEPA, VICReg, LeJEPA) predict one network's learned feature representation from another view or visible context, pairing that agreement loss with collapse safeguards—either asymmetric exponential-moving-average (EMA) teachers with stop-gradient and centering/sharpening, or explicit batch distribution constraints like variance-covariance penalties (VCReg) and sketched 1D Gaussian projections (SIGReg).
2. **Why it helps:** Predicting abstract feature targets lets the representation discard unpredictable pixel-level texture (where 9,000 background pixels can outweigh 100 contact pixels by 90x under equal per-pixel MSE), while EMA asymmetry or SIGReg distribution matching penalizes trivial constant or outlier-concentrated embeddings so different scenes must occupy distinct regions of feature space.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Whenever the training target is itself produced by a learning network without negative pairs, the loss has a severe proxy gap: outputting the exact same constant vector for every input achieves zero prediction error while erasing all scene information. Even second-order variance and covariance checks (VCReg) can be gamed by placing 196 of 200 images at the origin and 4 outliers far away, so controlling collapse requires inspecting distribution shape (SIGReg) and verifying task usefulness with downstream readouts.
4. **Simple picture:** Imagine two teammates grading each other's summaries of different photos without an outside answer key: if they cheat by writing the word 'same' on every card, they agree 100% of the time yet record nothing about the photos; to stop that cheat, you either freeze one teammate's slower notebook and rebalance its favorite words (DINO/JEPA) or require their stack of cards across many photos to spread smoothly across every direction on a board (SIGReg).
5. **Disproof test:** Train a learned-target encoder with only view or masked-feature agreement and turn off both EMA/stop-gradient asymmetry and distribution regularization (or construct a batch where 98% of points sit at the origin with 4 symmetric outliers under VCReg): if the loss still drives embeddings to collapse or if SIGReg-trained embeddings encode only an irrelevant Gaussian noise variable that scores at chance on frozen spatial, motion-direction, or action-conditioned control probes, then low prediction and regularization loss did not close the task-relevance gap.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `summary`, `cheat`, `spread`, `direction`, `hidden`
- **Question & purpose:** If a learner predicts its own summary of hidden image parts instead of raw pixels, what stops it from cheating by giving the exact same summary for every picture?
- **Plain answer:** Predicting raw pixels can waste effort on huge backgrounds while missing a tiny contact spot. Predicting a compact summary of hidden parts avoids copying every pixel, yet opens a giant cheat. If the learner writes the exact same summary for every picture, its guess matches perfectly with zero error. To stop that cheat without outside negative pairs, one method uses a slower moving teacher that stays centered and sharp. Another method checks the spread of summaries across many pictures along random direction lines, forcing them into a smooth bell shape.
- **Answer-changing condition:** Even when summaries spread nicely across pictures and never collapse to one point, the learner can still fail. It fails if it spreads pictures using an irrelevant detail instead of the motion or contact cues the real job needs.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A coach judging players' scouting notes without seeing the game tape: to prevent players from copying a single blank template so all notes match, the coach
