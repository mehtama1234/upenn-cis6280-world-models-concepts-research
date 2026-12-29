# upenn-cis6280-world-models-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 23

## Source: `analysis/survey/syllabus-and-resources-survey.md`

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
| 5 | Con

## Source: `analysis/survey/world-models-trends-and-subtrends-atlas.md`

---
id: survey:world-models-trends-and-subtrends-atlas
title: "UPenn CIS 6280 World Models: Deep-Why Trends and Subtrends Atlas"
source: "analysis/survey/taxonomy.json"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Every Frontier in World Models Solves One Physical Bottleneck While Exposing Another

Modern world-model research pushes across compact predictive embeddings, interactive video simulators, imagined policy learning, and physical verification. Each direction removes one concrete bottleneck while exposing a distinct failure mode. This atlas maps the verified 2025–2026 frontier and emerging 2027–2029 directions across UPenn CIS 6280.

## Dropping Pixel Reconstruction Lets Compact Predictors Track What Actions Actually Change

Raw pixel losses waste finite network capacity on uncontrollable lighting, shadows, and background clutter. Joint-embedding architectures predict abstract state features directly instead.

### V-JEPA and V-JEPA 2 Self-Supervised Video Prediction (`information`, Active 2025–2026)

V-JEPA (`arXiv:2404.08471`) and V-JEPA 2 (`arXiv:2506.09985`) mask video blocks in latent space and predict missing future features without reconstructing pixels. Ignoring unpredictable texture focuses capacity on object permanence and rigid motion.

Without safeguards, the encoder collapses to constant vectors. Comparing 3-second action-planning accuracy of pixel-MSE predictors against V-JEPA 2 tests whether dropping pixels preserves controllable dynamics.

### Energy-Based Latent Planning (`feedback_or_delay`, Active 2025–2026)

In V-JEPA 2 (`arXiv:2506.09985`), a planner optimizes candidate action sequences to minimize latent distance to a goal image. This removes the need for a hand-written reward function.

Local minima in latent space still trap gradient planners around obstacles. Testing goal-reach rates on occluded tabletop tasks with 1-step versus 15-step latent MPC exposes that boundary.

### Target EMA Anti-Collapse Stabilization (`incentive_or_proxy_gap`, Active 2025–2026)

In Assran et al. (`arXiv:2404.08471`), the predictor matches an exponential moving average (EMA) target encoder with stop-gradient. Asymmetric target lag forces features to track real scene changes.

Poor EMA decay rates freeze learning or allow slow feature drift. Removing target EMA stop-gradient and logging latent variance over 500 steps verifies the collapse mechanism directly.

### Hierarchical Multi-Timescale Abstraction (`waiting_or_movement`, Emerging 2027–2029)

In the CIS 6280 syllabus, stacked predictors run at millisecond clocks for contact and slow clocks for multi-minute goals. Coarse temporal jumps reduce compounding frame-by-frame drift.

Misaligned clock boundaries cause brittle subgoal handoffs. Comparing 60-second navigation drift between 30-Hz rollouts and two-level hierarchical rollouts tests this design.

## Passive Video Generators Cannot Steer or Remember a Room Without Action Conditioning and 3D Memory

Passive video diffusion produces fluent clips yet cannot respond to steering or remember rooms after a turn. Four research lines convert video generators into interactive simulators.

### Genie Unsupervised Latent Action Discovery (`information`, Active 2025–2026)

Genie (`arXiv:2402.15391`) learns discrete latent action tokens from unlabeled internet video by inferring frame-to-frame changes. This leverages massive unlabeled video archives instead of tiny teleoperation logs.

Latent action tokens still entangle camera motion with object motion. Holding one token constant across unseen rooms tests whether its physical effect stays consistent.

### NVIDIA Cosmos World Foundation Models (`boundary_constraint`, Active 2025–2026)

NVIDIA Cosmos (`arXiv:2501.03575`) trains physical-AI video tokenizers and diffusion models with 3D-consistent guardrails. Teams synthesize rare driving crashes and manipulation edge cases without risking hardware.

Generated clips still violate momentum conservation or pass solid objects through walls. Auditing contact penetration and gravity acceleration across 100 generated robot-grasp videos checks physical fidelity.

### DIAMOND and GameNGen Real-Time Diffusion (`feedback_or_delay`, Active 2025–2026)

DIAMOND (`arXiv:2405.12399`) and GameNGen (`arXiv:2408.14837`) run few-step diffusion at 20+ frames per second using noise-augmented conditioning. Crisp detail preserves small projectiles and hazards that blurry V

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

---
id: "course_concept:cis6280-l01-world-models-overview"
title: "World Models: Learning an Internal Simulator to Act and Reason"
source: "raw-material/extracted/lecture-01-world-models-overview.txt"
sha256: "6dfaecd7ec96dd1a2408e7d245c205f9ef96b026ac6bcbeb580b490a7a0e372e"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# World Models: Learning an Internal Simulator to Act and Reason

A world model is an internal simulator inside an agent. It keeps a working picture of the current world. It also predicts how the world changes after a chosen move. Instead of reacting blindly to the current camera view, the agent tests moves internally first.

## Why Can Pure Reflexes Fail in the Physical World?

In the 1980s, Rodney Brooks built simple robots with no internal map. They followed a fast reflex loop. They looked, reacted at once, and looked again. That reflex loop works when mistakes are cheap and feedback arrives right away.

Physical tasks break that condition when damage happens before feedback returns. Suppose a robot reaches for a cup behind a tall block tower. If the arm moves straight ahead, it hits the tower. The blocks fall over before the robot feels the bump.

That crash exposes a root limit: delayed and irreversible feedback. Once the tower falls, feedback comes too late for the current try. Digital coding agents such as OpenAI Codex run fast tests and undo edits cleanly. Physical robots such as V-JEPA 2 face blocked views, real contact, delay, and breakage.

## Why Separate Predicting Consequences from Choosing Actions?

A reactive reflex ties one scene directly to one fixed move. If the goal changes, that fixed reflex breaks. If a new obstacle appears, the reflex fails again. The agent must relearn a brand-new response for every scene and goal pair.

A world model splits this job in two. First, it predicts the consequence of each candidate move. Second, a planner uses those predictions to pick the best move.

This split lets the agent reuse cause-and-effect knowledge across new goals. Suppose the user now asks the robot to push the blocks instead of grabbing the cup. The physical rules stay the same. Only the action choice changes.

## Why Must an Internal Representation Drop Some Details and Keep History?

A representation is a compact summary carried forward from camera views and past moves. Raw camera frames hold millions of pixel numbers. Most of those numbers do not affect what happens next. For a block tower, paint color does not decide whether it falls. Which block supports which other block decides everything.

A single still photo also hides motion. From one frame alone, you cannot tell which way a ball rolls. Keeping a summary of past frames and past commands fills in that hidden motion.

Yann LeCun shows this with a falling bottle. Nobody can predict every air swirl or tiny vibration around the bottle. You only need an abstract summary that predicts whether the bottle tips, rolls, or breaks.

## Why Does Action-Conditioned Prediction Matter More Than Passive Video?

Passive prediction only guesses what happens if nobody touches the scene. Action-conditioned prediction asks what happens if the agent takes a specific move. That shift turns a passive observer into a decision maker.

Five foundational ideas from the field point to this link:

- Ilya Sutskever ties strong prediction to deep compression of hidden causes.
- Jitendra Malik notes that web text lacks physical contact experience.
- Richard Sutton argues that agents learn by predicting action consequences.
- Fei-Fei Li emphasizes three-dimensional spatial structure.
- Yann LeCun argues for abstract prediction over raw pixel copying.

Modern systems apply this idea across six major domains:

- Genie 3 builds interactive video worlds that respond to user actions.
- Marble creates persistent three-dimensional worlds that users can edit.
- GAIA-4 simulates driving counterfactuals under different steering moves.
- GraphCast forecasts 10-day global weather in under one minute.
- AIDO Cell 1.0 predicts how a virtual cell reacts to perturbations.
- DayDreamer lets real robots practice moves inside imagined trials.

## Why Do Multi-Step Imagined Rollouts Drift Over Time?

A rollout is a multi-step imagined sequence. The model predicts step one from the current state. It then feeds that predicted step back in to predict step two. This loop repeats across a chosen horizon.

Because ea

## Source: `analysis/why-ladder/l02-probabilistic-formulation-rollouts.md`

---
id: "course_concept:cis6280-l02-probabilistic-formulation-rollouts"
title: "Probabilistic World Models: From Historical Roots to Latent Transitions"
source: "raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt"
sha256: "1f83531bd4cbdfd6f1270b1e1416fc3ebf66f6c6dc12c22ed61aa2835bc65029"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Probabilistic World Models: From Historical Roots to Latent Transitions

When a robot pushes a block, the same camera views and same push can still give different results. Hidden details such as surface grip, mass, or exact contact angle stay outside the image. A probabilistic world model handles this missing information. It predicts odds over possible futures instead of forcing one single guess.

## Why Did Five Separate Fields Converge on World Models?

Modern world modeling grew from five older research lines. Each field hit the same need for an internal predictive model:

- Cognitive science: Kenneth Craik proposed internal surrogates in 1943. Edward Tolman showed cognitive maps in 1948. Philip Johnson-Laird studied mental models in 1983.
- Cybernetics and state estimation: Norbert Wiener studied feedback in 1948. Richard Bellman framed transitions in 1957. Rudolf Kalman separated hidden state from noisy readings in 1960. Conant and Ashby stated the Good Regulator Theorem in 1970.
- Planning and system identification: Shakey and STRIPS used symbolic rules in 1971. Model Predictive Control began in 1978. SLAM mapped unknown spaces from 1985 to 2006.
- Imagined trials in control: Richard Sutton built Dyna in 1990. Jurgen Schmidhuber trained differentiable environment models in 1990. Jordan and Rumelhart used forward models in 1992. PILCO solved control in 17.5 seconds of real interaction in 2011 using uncertainty-aware rollouts.
- Deep latent models: Oh et al. and E2C appeared in 2015. Ha and Schmidhuber built V-M-C in 2018. PlaNet, Dreamer, MuZero, JEPA, Genie 3, and Marble followed through 2025.

Every lineage found that reliable control needs a state summary and a consequence predictor.

## Why Compress Past Observations into a Latent Predictive State?

History `h_t` holds all past observations up to time `t` and all past actions before time `t`. The candidate next action `a_t` stays outside `h_t`. That separation lets us test different candidate moves from the exact same history.

Storing every raw pixel from the past is slow and noisy. An encoder `E_theta(h_t)` compresses history into a compact vector `z_t`. This vector is called the latent predictive state. A latent state is a hidden numerical summary that keeps details needed for forecasting.

Different network types build this summary in different ways. An MLP ignores image grids. A CNN reads spatial layout in one frame without tracking time. An RNN carries recurrent memory across steps. A Transformer uses self-attention to connect distant frames directly.

## Why Must a World Model Output Odds Instead of One Single Guess?

A single deterministic guess assumes visible history fixes the future completely. Physical scenes break that assumption because of a root information limit.

Camera views omit hidden friction, object weight, and motion outside the frame. Given the same visible history and same push, a block may stick, slide partway, or topple.

Forcing one single guess under squared error averages those valid outcomes together. That average lands in an impossible middle spot. Outputting a conditional probability distribution `p_theta(Y_{t+1:t+H} | z_t, a_{t:t+H-1})` fixes this. It spreads probability across every future consistent with the hidden details.

## Why Train World Models with Negative Log-Likelihood?

Negative log-likelihood, or NLL, scores how well a model assigns odds to real outcomes. After the real future `y` happens, we look up the probability the model gave `y`.

High assigned probability earns a small penalty. Near-zero assigned probability earns a huge penalty. For discrete outcomes, the model outputs category odds via a softmax layer. For continuous outcomes, it often predicts a Gaussian mean and variance.

Minimizing NLL forces the model to cover every outcome that actually occurs. It cannot ignore real failure branches without taking severe penalties.

## Why Does a Forward Model Avoid the Ambiguity of an Inverse Model?

A forward model takes the current state and a candidate action. It th

## Source: `analysis/why-ladder/l03-environments-simulators-rollouts.md`

---
id: "course_concept:cis6280-l03-environments-simulators-rollouts"
title: "Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap"
source: "raw-material/extracted/lecture-03-environments-simulators-rollouts.txt"
sha256: "3dad7706e803d256f27cf219c9a5bda53e7ea1a5c17f84e7bc5df8ae95b080e0"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap

A physics simulator runs motion equations on a computer. It lets an agent test thousands of moves safely without breaking hardware. Inside the engine, one robot command triggers a strict sequence of substeps, collision checks, and impulse updates. Tracing those steps explains why policies trained in clean simulation still fail in reality.

## Why Separate the Environment Interface from the Physics Engine?

A benchmark such as PushT splits its software into two clean parts. The environment interface, such as Gymnasium's `reset` and `step`, sets the contract. It defines what actions go in and what observations and rewards come out.

The transition engine, such as Pymunk, actually advances the hidden physical state `s_t`. Keeping these parts separate lets engineers change rewards or visuals without touching physics math. It also separates true physical state `s_t` from pixel observation `o_t`.

Executable simulators give four powers that real hardware lacks:

- Reset: return to the exact same starting state at zero cost.
- Branch: test several different moves from one identical moment.
- Repeat: replay a rollout bit for bit to debug failures.
- Parallelize: run thousands of simulated worlds at once.

## Why Break One Robot Action into Many Tiny Physics Substeps?

In PushT, the policy acts at 10 Hz, sending one command every 100 milliseconds. Jumping a full 100 milliseconds at once would break collision math. Fast objects would pass straight through walls before any contact check ran.

To stop tunneling, the simulator runs two clocks. Each 100-millisecond control step splits into `K = 10` physics substeps of `dt = 10` milliseconds each. First, the action becomes a target point `p* = p_t + 100 a_t`. Next, a PD controller computes acceleration `a_cmd = k_p(p* - p) - k_d v` to pull the pusher toward `p*`.

On every substep, the engine uses semi-implicit Euler integration. It updates velocity first, then moves position with that new velocity. That update stays more stable than forward Euler and changes the exact substep of first contact.

## Why Do Sharp Contact Boundaries Make Simulation Fragile?

Collision checks run in two stages on every substep. Broad-phase checks bounding boxes to skip distant shapes quickly. Narrow-phase geometry finds exact contact points `c`, surface normals `n`, and tangents `t`.

When two shapes approach with closing speed `v_n = v_rel . n`, the solver applies a brief contact impulse `J`. That instantaneous push shifts straight-line speed by `J / m`. When contact hits off-center with lever arm `r`, it also adds spin `Delta omega = (r x J) / I`.

Friction obeys Coulomb's law `|j_t| <= mu j_n`. Pymunk runs `space.iterations = 10` solver passes to settle multiple contacts together. Here we hit a root boundary constraint. Contact switches sharply between separating, sliding, and sticking. A tiny shift in angle or step size flips the active mode and makes trajectories jump.

Three-dimensional engines such as MuJoCo or Genesis extend this same structure. They track 3D pose with rotation matrices or quaternions, joint angles `q`, forward kinematics `FK(q)`, and motor torques.

## Why Can Parameter Tuning Alone Never Close the Sim-to-Real Gap?

The sim-to-real gap is the mismatch between simulated rules and physical reality. Lecture 3 identifies five distinct sources of this gap:

- Sensing errors between noisy camera readings and exact simulator state.
- Parameter non-identifiability, where one test cannot separate mass, friction, and damping.
- Model-form limits, such as treating bendable rubber as stiff rigid bodies.
- Physical loop delay of 50 to 100 milliseconds between sensing and motor response.
- Sharp contact mode boundaries and finite solver passes that flip stick versus slip.

A rigid-body simulator is an exact oracle only for its written equations. Changing mass or friction numbers cannot create rubber compliance or motor delay when those mechanisms do not exist in the e

## Source: `analysis/why-ladder/l04-state-space-models-belief-inference.md`

---
id: "course_concept:cis6280-l04-state-space-models-belief-inference"
title: "State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues"
source: "raw-material/extracted/lecture-04-state-space-models.txt"
sha256: "5cbd543f906800e104f4aaaea1d145b5d5ce2b1b0369c1f747736579685f8d3b"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues

One noisy sensor reading cannot reveal hidden motion. Knowing where a cart sits right now says nothing about its speed. State-space models solve this partial-information problem by combining motion rules with a sequence of noisy clues.

## Why Separate the Hidden World State from the Sensor Observation?

A State-Space Model, or SSM, separates hidden reality from noisy measurements. The hidden state `s_t` holds every physical detail needed to predict the next state given action `a_t`. That rule is the Markov property: older states add no extra information once `s_t` is known.

The observation `o_t` is the noisy clue our sensor reports, such as a jittery position reading or camera image. Three probability laws define the full model:

- Initial law `p(s_0)`: where the hidden state starts.
- Transition law `p(s_{t+1} | s_t, a_t)`: how physics and actions move the hidden state.
- Observation law `p(o_t | s_t)`: how the hidden state produces noisy clues.

Keeping `s_t` and `o_t` separate stops the agent from mistaking sensor noise for physical motion.

## Why Does One Sensor Reading Leave Hidden Motion Underdetermined?

This exposes a root information limit. Suppose a cart moves along a straight line with hidden position `p_t` and hidden speed `v_t`. Our sensor only reports noisy position `o_t = p_t + noise`.

One single position reading fits every possible speed. That is structural ambiguity, not just measurement noise. Even a noise-free position reading at one instant cannot reveal speed.

Two readings taken at consecutive steps break the tie. Comparing `o_1` with `o_0` shows how far the cart moved. In linear systems, the observability matrix `O_H` stacks sensor and motion matrices across `H` steps. When `O_H` has full column rank `n`, a noise-free window uniquely identifies the starting hidden state. For 1D position and speed, two steps give `rank(O_2) = 2`, making speed observable.

## Why Must a Filter Track Uncertainty Spread Alongside Its Best Guess?

Keeping only one point guess leaves the agent blind to trust levels. Should it trust its motion prediction or the fresh noisy reading? A Bayesian belief filter tracks a full probability distribution `p(s_t | h_t)` over the hidden state given past history.

In a Linear-Gaussian State-Space Model (LGSSM), that belief is a Gaussian with mean and covariance `P`. The Kalman filter updates this belief in two alternating steps:

- Predict: advance mean and covariance using linear motion, adding process noise `Q` as uncertainty grows.
- Correct: subtract the predicted observation from the new reading `o_t` to form the innovation residual `nu_t`.

The Kalman gain `K = P^- C^T S^-1` weights that surprise automatically. High sensor noise keeps `K` small so the filter trusts motion predictions more. High prediction uncertainty raises `K` so the filter trusts the new clue more.

## Why Can a Position-Only Sensor Update Hidden Velocity?

The link lives in the off-diagonal cross-covariance `P_vp^-` inside `P^-`. Cross-covariance measures how predicted position errors and predicted speed errors move together.

If true speed was higher than guessed, the cart also arrives further ahead than predicted. Seeing a positive position surprise therefore gives direct evidence that hidden speed is higher too. Because `P_vp^-` is nonzero, one position surprise updates both position and hidden speed at once.

Deterministic verification in `lab05_kalman_belief_filter` confirms this gain. Closed-loop Kalman filtering cuts position RMSE to `0.2208`. Raw sensor readings alone yield `0.4507`, and open-loop rollout without sensor updates drifts to `3.3985`.

## Why Can We Learn Unknown Dynamics Straight from Observed Clues?

An SSM supports three jobs: defining the model, inferring beliefs, and learning parameters. The Kalman forward pass outputs predicted observation mean and variance `S_t` at every step. That yields the exact sequence negative log-likelihood directly.

Each step balances two terms: normal

## Source: `analysis/why-ladder/l05-self-supervised-representations-i.md`

---
id: "course_concept:cis6280-l05-self-supervised-representations-i"
title: "Self-Supervised Representations I: Learning Visual Structure Without Labels"
source: "raw-material/extracted/lecture-05-representation-learning-i.txt"
sha256: "7210f056d916da5d4afedab8a7da824be9ef8bc7713da4b173a053471053c630"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Self-Supervised Representations I: Learning Visual Structure Without Labels

World models need visual features that track object position, angle, and contact points. Hand-labeling every variable across millions of robot frames costs far too much. Self-supervised learning solves this sample-support limit by turning unlabeled images into training quizzes.

## Why Cannot Hand Labels or Task Rewards Supply Enough Visual Supervision?

Supervised learning requires human labels for every image. Reinforcement learning rewards often arrive only once at the end of a long task. Neither source supplies dense spatial supervision across raw video streams.

That shortage is a root sample-support limit. In PushT, an encoder `e = E_phi(o)` must extract the pusher, the T-block, and the contact point. Finn et al. showed in 2016 that pushing a T-block stem causes a totally different spin than pushing its crossbar.

Self-supervised learning generates free targets straight from unlabeled data. Three main families exist: reconstruction, contrastive matching, and learned targets. This lecture covers reconstruction, contrastive matching, and frozen feature evaluation.

## Why Does Blocking Easy Shortcuts Decide Whether a Pretext Quiz Works?

A pretext task is a self-made quiz built from unlabeled pictures. Early quizzes predicted image rotation (RotNet) or unscrambled shuffled tiles (Jigsaw). Later methods rebuilt clean pixels from noisy inputs (Denoising Autoencoders).

Masked Autoencoders (MAE) hide 75 to 80 percent of image patches and rebuild only the missing pixels. AIM and AIMv2 predict the next patch in scan order, with AIMv2 combining text and image losses (`L = L_text + alpha L_img`).

Every quiz fails if an easy copying shortcut stays open. In Jigsaw, touching tiles let the encoder match raw edge pixels without learning object shape.

Lecture 5 reports a controlled Jigsaw test that proves this point:

- No gap between tiles: 98 percent Jigsaw quiz accuracy, yet only 47.7 VOC detection mAP.
- Small gap between tiles: 88 percent Jigsaw quiz accuracy, yet 52.6 VOC detection mAP.

A higher quiz score is worthless when the learner solves it by cheating.

## Why Must Contrastive Matching Pair Positive Views with Competing Negatives?

Contrastive learning creates two altered views of one image and pulls their features together. SimCLR matches two cropped views of one photo. CLIP and SigLIP match an image with its caption.

Pulling matching views together with no negatives causes instant constant collapse. The encoder outputs the exact same constant vector for every picture. Error hits zero while all scene structure vanishes.

InfoNCE prevents collapse by pushing each positive pair away from many batch negatives using temperature-scaled softmax. Even then, shortcuts still sneak in. Two crops from one photo share matching color histograms, so SimCLR needs strong color jitter to force shape learning.

Negative sampling introduces two practical limits:

- Batch scale: SimCLR needs huge negative pools, such as 100-GPU all-gather sharing 51,200 vectors. SigLIP avoids global softmax by scoring pairs independently with a sigmoid loss.
- False negatives: in robot video, adjacent frames look nearly identical, yet different frame IDs wrongly push similar physical states apart.

## Why Does a Good Representation Need Both Invariance and Equivariance?

What counts as nuisance depends strictly on the downstream job. Invariance ignores a change so `E(To)` stays close to `E(o)`. That helps keep object identity stable under shifting light.

Equivariance tracks a change predictably so `E(To)` transforms cleanly with `T`. For a robot pushing a T-block, dropping orientation destroys control. If a quiz builds invariance to color or rotation, later tasks needing traffic-light color or block angle will fail.

## Why Test Frozen Features with Linear and Attentive Probes?

To test whether features make physical variables readable, researchers freeze the encoder and train a small head on labeled test data. A linear probe fits `y_hat = W e + b`, for e
