# upenn-cis6280-world-models-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 8

## Source: `research/deep-surveys/autoregressive-video-forcing-and-flow-maps.md`

---
title: "A Video Model Trained Only on Perfect Clips Panics the Moment It Makes One Small Mistake"
slug: "sequential-video-forcing-and-flow-maps"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Video Model Trained Only on Perfect Clips Panics the Moment It Makes One Small Mistake

Offline video generators create crisp short clips, yet they fail when steered as live interactive world simulators. Two linked limits break them. Small frame errors compound over time, and multi-step denoising takes too long per frame. This survey traces Lectures 11 through 14 and the normalizing-flows special topic.

Verified local sources:
- `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt`
- `raw-material/extracted/lecture-12-video-diffusion-models.txt`
- `raw-material/extracted/lecture-13-video-world-models-fast-sampling.txt`
- `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt`
- `raw-material/extracted/special-topic-normalizing-flows-world-models.txt`
- `data/exports/lab-verification-results.json` (`lab02_video_self_forcing`)

## An Offline Video Model Breaks the Moment a User Steers It Live

Lecture 12 explains how standard video diffusion models process an entire clip at once. They use U-Nets or Diffusion Transformers across space and time. Full space-time attention links every patch in every frame at $O(T'^2 S^2)$ cost.

Factorized attention splits space and time to $O(T' S^2 + S T'^2)$ cost. Both designs assume the full clip is fixed in advance. An interactive world model cannot read future frames because the user has not chosen future actions yet.

It must generate frames causally, one chunk at a time, as new commands arrive. Switching an offline bidirectional generator to causal rollout hits two strict limits.

First, training always showed spotless ground-truth past frames. The model fails when fed its own slightly flawed outputs. Second, standard diffusion or flow ordinary differential equations need dozens of sequential passes per chunk. Those twin limits are feedback drift and waiting delay.

## Training Only on Spotless Past Frames Guarantees Drift on Self-Generated Rollouts

Under Teacher Forcing, a causal model predicts frame $t+1$ from spotless ground-truth frames $1$ through $t$. Training runs fast and looks stable because every input prefix is exact. At inference time, however, no ground-truth future exists.

The model must condition on its own previous predictions instead. Even a tiny blur or shifted edge in frame `5` pushes the input slightly off the clean training distribution.

The model has never practiced recovering from its own mistakes. Frame `6` therefore carries a larger mistake. Over dozens of frames, error compounds rapidly, a failure called exposure bias.

Lab 02 (`lab02_video_self_forcing`) measures this feedback limit across a 50-step sequential frame-by-frame rollout. A model trained under Teacher Forcing drifts to a step-50 error of `4.2374`. If training inputs matched deployment inputs perfectly, exposure bias would vanish and step-50 error would stay small.

## Noising Each Frame Independently Teaches a Model to Recover From Imperfect History

Lecture 13 introduces Diffusion Forcing as a structural fix for exposure bias. Standard training gives every frame in a clip the same noise level. Diffusion Forcing instead assigns an independent noise level to each time position.

During training, the model must denoise a future frame while conditioning on past frames that are partly noisy. This teaches the generator to expect imperfect history rather than spotless ground-truth prefixes.

When deployed autoregressively, the model handles its own slightly flawed past frames the same way it handled noisy history in training. It continues denoising forward without treating small past errors as severe shocks.

A direct disproof test compares Diffusion Forcing against uniform-noise training on 50-step rollouts. If independent per-position noise did not teach error recovery, both models would drift at the same rate.

## Practicing on Its Own Generated Rollouts Teaches a Video Model to Self-Correct

Even with independent per-frame noise, random Gaussian noise does not match a generator's real self-compounding rollout errors. Lecture 14 introduces Self Forcing to close that remaining feedback gap. During training, the causal model generates its own rollout prefixes using a rolling key-value cache and random denoising exit steps.

No pair

## Source: `research/deep-surveys/evaluating-world-models-and-systems-taxonomy.md`

---
title: "A Model Can Generate Cinema-Quality Video and Still Fail to Pick Up a Mug"
slug: "evaluating-world-models-and-systems-taxonomy"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Model Can Generate Cinema-Quality Video and Still Fail to Pick Up a Mug

A world model can produce glossy video while breaking basic physics and misguiding every robot decision. Picking the right model requires separating visual appeal from physical accuracy and closed-loop control utility. This survey synthesizes the CIS 6280 syllabus readings, the World Labs taxonomy, and modern world-model benchmarks.

Verified local sources:
- `analysis/survey/syllabus-and-resources-survey.md`
- `analysis/survey/taxonomy.json`
- `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
- `raw-material/resources/fetched/from-words-to-worlds-fei-fei-li.txt`
- `raw-material/resources/fetched/genie-google-deepmind.txt`
- `raw-material/resources/fetched/marble-world-labs.txt`
- `raw-material/resources/fetched/gaia-4-wayve.txt`
- `raw-material/resources/fetched/aido-cell-simulator-genbio-ai.txt`
- `raw-material/resources/fetched/daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`
- `papers/CATALOG.md`
- `data/exports/lab-verification-results.json` (`lab08_visual_proxy_vs_physics_eval`)

## Renderers Paint Pixels, Simulators Hold Geometry, and Planners Choose Actions

Reviewing all `35` syllabus resources reveals one clear split from World Labs' *A Functional Taxonomy of World Models*. First, Renderers such as Genie train on abundant 2D internet video to synthesize interactive visual rollouts.

However, Renderers lack persistent 3D state and physical conservation rules. Second, Persistent 3D and Multi-Scale Simulators include Marble, GAIA-4, and the AIDO Cell Simulator.

They preserve spatial geometry, reactive driving counterfactuals, or cellular perturbation dynamics. Yet they face severe scarcity of 3D and scientific training data.

Third, Planners and latent control models include DreamerV3, DayDreamer, joint-embedding video predictors, and DINO-WM. They predict compact task-relevant states for fast hardware control.

Planners give up photorealistic video output and risk simulator exploits during optimization. No single class wins every task because each handles a different data or physical constraint.

## Grading a World Model by Visual Sharpness Selects Systems That Fail Real Control

CIS 6280 reserves its capstone session for evaluating world-model utility, reliability, and open problems. Standard video metrics such as `FID` and aesthetic preference check whether frames look sharp and smooth.

They do not check whether objects conserve mass, persist behind occluders, or obey steering commands. This creates a sharp incentive and proxy gap.

A model can win top visual scores while shrinking moving objects or ignoring action switches. It can even invent new doors after a camera turns around. Selecting by visual score therefore picks the wrong system for physical control.

Lab 08 (`lab08_visual_proxy_vs_physics_eval`) measures this exact selection loss. Picking the top model by visual aesthetics chooses a glossy 2D renderer. That renderer hits only `31.0%` closed-loop task success.

Picking by physical utility selects a grounded 3D World-Action Model at `92.0%` closed-loop success. That exposes a `61.0` percentage-point loss caused by the visual-proxy gap.

A direct disproof test ranks candidate world models by aesthetic score and by closed-loop task success on the same benchmark. If visual rank tracked control rank reliably, that `61.0`-point gap would vanish.

## Passive Video Replay Never Tests What Happens When an Agent Changes Course

Testing a world model on recorded open-loop videos only checks whether it repeats past footage. As GAIA-4 notes in autonomous driving, a passive *world-on-rails* replay never shows how other drivers react when the ego car swerves.

True utility requires counterfactual testing. Counterfactual testing checks what happens when the agent deliberately departs from recorded logs.

WorldModelBench (NeurIPS 2025) evaluates `14` models with `67K` human labels to catch physical failures such as mass-conservation breaches. Its automated judger beats GPT-4o by `+8.6%`.

WorldScore (ICCV 2025) compares `19` 3D, 4D, and video models across `3,000` scenes. It scores controllability, visual quality, and dynamics together.

## Flawed Benchmark Protocols Scramb

## Source: `research/deep-surveys/foundations-simulators-and-belief-inference.md`

---
title: "A Robot That Trusts Only Its Sensors Gets Fooled by Noise; One That Trusts Only Memory Drifts Off Course"
slug: "foundations-simulators-and-belief-inference"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Robot That Trusts Only Its Sensors Gets Fooled by Noise; One That Trusts Only Memory Drifts Off Course

A robot in a real room cannot undo a mistake after it knocks over a stack of blocks. Before it moves, it must estimate hidden physical state and test future outcomes. This survey traces Lectures 1 through 4 from reactive control to exact belief updates.

Verified local sources:
- `raw-material/extracted/lecture-01-world-models-overview.txt`
- `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt`
- `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt`
- `raw-material/extracted/lecture-04-state-space-models.txt`
- `raw-material/extracted/lecture-04-lgssm-handwritten-notes.txt`
- `data/exports/lab-verification-results.json` (`lab05_kalman_belief_filter`)

## Reacting Only to the Current Frame Fails Whenever a Physical Mistake Cannot Be Undone

Software tools let a program edit code, run a test, and undo any mistake. Physical robots have no free reset button. A camera sees only one side of an object. Sensor signals also arrive late.

Lecture 1 shows this limit with a cup-and-tower failure sequence. The arm reaches, touches the stack, knocks it down, and only then gets feedback. By the time the camera sees the tilt, gravity has already won.

Rodney Brooks studied purely reactive control. A reactive controller maps current sensor readings directly to motor commands without looking ahead. That rule works only when recovery is cheap and fast.

When contact cannot be undone, a robot must predict outcomes before it moves. Lecture 1 therefore splits world modeling into three concrete jobs: representation, prediction, and interaction.

The root limit is missing information combined with feedback delay. A clear disproof test checks a memoryless reactive controller on irreversible contact tasks under `50` to `100 ms` loop delay. If it matched a lookahead planner, internal prediction would not be needed.

## Independent Research Fields Converged on Predicting Distributions Over Hidden State

Lecture 2 traces five lines of research across eight decades. Cognitive science began with Kenneth Craik in 1943 and Edward Tolman in 1948. Control theory added Norbert Wiener in 1948 and Richard Bellman in 1957. Rudolf Kalman followed in 1960, and Conant and Ashby followed in 1970.

Artificial intelligence and robotics built Shakey with STRIPS, system identification, model predictive control, and Dyna. Later work added Jurgen Schmidhuber in 1990, SLAM, PILCO, and World Models in 2018. Modern systems include PlaNet, Dreamer, MuZero, joint-embedding predictors, Genie 3, and Marble.

Every field faced the same core problem. An agent sees only partial past data. Yet it must choose actions for an unseen future.

Lecture 2 writes all of these systems in one shared probabilistic form. An encoder compresses past readings and actions $h_t = (o_{\le t}, a_{<t})$ into a compact state $z_t = E_\theta(h_t)$. A predictor then outputs a probability distribution over future outcomes $p_\theta(Y_{t+1:t+H} \mid z_t, a_{t:t+H-1})$.

Using a probability distribution tracks multiple possible futures instead of guessing one fixed path. If a task were fully observable and noise-free, a plain lookup table would work. In that case, probabilistic encoding would add no gain.

## Coarse Control Ticks Let Solid Objects Tunnel Through Each Other Without Fine Physics Substeps

Lecture 3 inspects one PushT `env.step(action)` call inside Gymnasium and Pymunk. The agent sends commands on a `10 Hz` control clock. That means ten commands each second. Each command sets a relative target $p^\star = p_t + 100 a_t$.

Inside that single control step, the simulator runs $K = 10$ smaller physics substeps. Each substep lasts $dt = 10\text{ ms}$. A proportional-derivative rule sets motor force from position error and current speed, $a_{\text{cmd}} = k_p(p^\star - p) - k_d v$.

The solver advances motion with semi-implicit Euler integration. That rule updates speed first and then updates position. Each substep runs broad and narrow checks to detect where solid shapes touch.

Off-center hits create an impulse $J$ that changes both straight-line speed $\Delta v$ and spin $\Delta \om

## Source: `research/deep-surveys/latent-planning-vs-imagined-policy-learning.md`

---
title: "A Robot That Only Looks Ahead a Few Steps Drives Straight Into a Dead End"
slug: "latent-planning-vs-imagined-policy-learning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Robot That Only Looks Ahead a Few Steps Drives Straight Into a Dead End

Once an agent owns a learned latent world model, it faces a clear architectural choice. It can search over candidate action sequences live at every step. Or it can train a fast policy offline inside imagined rollouts. This survey traces Lectures 7, 9, and 10 from variational autoencoders to receding-horizon planners and Dreamer.

Verified local sources:
- `raw-material/extracted/lecture-07-generative-models-i.txt`
- `raw-material/extracted/lecture-09-planning-control-world-models.txt`
- `raw-material/extracted/lecture-10-policy-value-world-models.txt`
- `raw-material/resources/fetched/world-models-ha-amp-schmidhuber.txt`
- `raw-material/resources/fetched/dreamerv3-hafner-et-al.txt`
- `data/exports/lab-verification-results.json` (`lab06_horizon_myopia_dreamer`)

## An Overpowered Image Decoder Can Ignore Its Compact State Completely

Lecture 7 links single-step state-space models ($T = 0$) to Variational Autoencoders, or VAEs. A VAE trains an encoder $q_\phi(z \mid x)$ to map an image $x$ into a compact latent code $z$. A decoder then rebuilds $x$ from $z$. Training maximizes the evidence lower bound, or ELBO, using the reparameterization trick so gradients pass through sampling.

Lecture 7 splits the regularization penalty into two terms: mutual information plus marginal mismatch, written $I_q(X; Z) + D_{\text{div}}(q_\phi(z)\,\|\,p(z))$. That split exposes a rate-distortion trade-off between compressing the code and keeping image detail.

When the decoder is very expressive, it can rebuild images on its own while ignoring $z$ completely. That failure is called posterior collapse. The encoder outputs pure prior noise so the penalty drops to zero, leaving zero useful state inside $z$.

Explicit VAEs also contrast with implicit generative adversarial networks. Those adversarial models play a minimax game and risk dropping whole data modes.

The root limit is information allocation inside a joint loss. A direct disproof test is simple. Freeze the encoder and check whether changing $z$ changes the decoder output. If the output barely moves, the latent code has collapsed.

## Strong Planners Actively Hunt for Unrealistic Loopholes Inside Imperfect Simulators

Lecture 7 reviews Ha and Schmidhuber's 2018 *World Models* system. It pairs a VAE image encoder with a mixture-density recurrent network, or MDN-RNN. That recurrent network predicts multimodal future latent states. A small linear controller then evolves via CMA-ES entirely inside imagined rollouts.

Training purely inside a learned simulator exposes an incentive gap called model exploitation. Any strong optimizer hunts for actions that maximize the simulator's predicted reward.

If the learned transition model holds an unrealistic loophole, the optimizer actively drives the agent into that false state. The policy earns high imagined scores while failing immediately in the real environment.

This happens because the learned dynamics were never grounded in those unseen states. Testing an imagined-only policy directly in the real environment separates genuine skill from simulator exploits.

## Executing Only the First Few Planned Steps Lets Live Sensors Cancel Model Drift

Lecture 9 contrasts exact quadratic planning in Linear-Gaussian models against nonlinear latent planning. In a nonlinear world, small model errors grow rapidly during a long open-loop action script. Receding-horizon Model Predictive Control, or MPC, bounds that error.

At each tick, the planner searches over a future horizon of $H$ steps to find a strong action sequence. Instead of running all $H$ steps blindly, the robot executes only the first $K \le H$ actions.

It then collects a fresh real reading, updates its state, and replans from scratch. For example, LeWorldModel plans with $H = K = 5$ macro-steps. That equals `25` underlying environment steps.

Re-observing reality resets accumulated prediction drift on every cycle. If a learned model had zero transition error, replanning would be unnecessary. Open-loop execution would then match closed-loop MPC.

## Searching Thousands of Candidate Moves Live Is Too Slow to Catch a Falling Cup

Gradient-based action search inside a nonlinear neural simulator often gets st

## Source: `research/deep-surveys/latent-world-models-and-jepa.md`

---
title: "Trying to Predict Every Moving Leaf in the Background Makes a Model Forget Where the Robot Arm Is"
slug: "latent-world-models-and-joint-embedding"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Trying to Predict Every Moving Leaf in the Background Makes a Model Forget Where the Robot Arm Is

Predicting every pixel of a future video frame wastes effort on shifting shadows and busy backgrounds. Latent world models compress frames into compact numerical states. They then predict how actions change those compact states. This survey traces Lectures 6, 8, 9, and 10 across latent predictors and imagined control.

Verified local sources:
- `raw-material/extracted/lecture-06-representation-learning-ii.txt`
- `raw-material/extracted/lecture-08-latent-world-models.txt`
- `raw-material/extracted/lecture-09-planning-control-world-models.txt`
- `raw-material/extracted/lecture-10-policy-value-world-models.txt`
- `raw-material/resources/fetched/` (Meta AI video joint-embedding technical note)
- `raw-material/resources/fetched/dino-wm-world-models-on-pre-trained-visual-features-zhou-et-.txt`
- `raw-material/resources/fetched/dreamerv3-hafner-et-al.txt`
- `data/exports/lab-verification-results.json` (`lab01_latent_jepa`)

## Reconstructing Every Pixel Lets Uncontrollable Background Motion Crowd Out the Robot

A pixel-reconstruction loss adds up the squared error at every pixel in an image. Large background areas hold far more pixels than a tiny robot tip touching a block. In the PushT task from Lecture 6, noisy background regions weigh up to `90x` more heavily than the contact zone between the pusher and the T-block.

Every neural network has a fixed representation budget. When the training loss rewards copying bright background flicker, the encoder spends its capacity on lighting and texture. Contact position gets crowded out.

The root limit is a proxy gap. Pixel error is a poor stand-in for control accuracy. Lab 01 (`lab01_latent_jepa`) tests this exact gap with a distractor variance ratio of `18.61x`.

In that lab, a pixel-reconstruction model captures `0` of the `2` controllable dimensions. Its planning mean squared error stays stuck at `1.0`. An action-conditioned latent predictor ignores the unpredicted background noise.

It captures `2` of the `2` controllable dimensions and cuts planning error to `0.0001`. This claim would be disproved if pixel reconstruction kept full control accuracy as background variance grew inside the same compact code size.

## Without Anti-Collapse Rules, a Compact Predictor Cheats by Outputting a Constant Vector

A joint-embedding predictive design drops the pixel decoder completely. Lecture 6 traces Yann LeCun's joint-embedding design alongside DINO, BYOL, image and video joint-embedding predictors, and LeWorldModel. An encoder maps a current frame and a future target frame into compact vectors. A predictor then forecasts the future vector from the current vector.

That setup admits a trivial shortcut. If the encoder outputs the exact same constant vector for every image, the predictor hits zero error immediately. The network satisfies the loss while carrying zero information about the world.

Non-contrastive latent methods block this collapse with explicit structural rules. DINO uses a slow moving average of encoder weights, called an exponential moving average teacher. It pairs that teacher with centering and sharpening.

VICReg adds direct penalties that keep feature variance high and cross-feature covariance near zero. LeJEPA and SIGReg push representations toward a Gaussian shape using random 1D projections.

That projection check costs $O(BMK)$ compute instead of the quadratic $O(BM^2)$ cost of full covariance matrices. If turning off these guards did not send feature variance to zero, the collapse diagnosis would be false.

## Action-Predictive Compact States Let a Robot Plan Without Ever Painting Video Frames

Once an encoder preserves task-relevant features, planning no longer needs synthetic video frames. Action-conditioned models such as action-conditioned video joint-embedding predictors, DINO-WM, and LeWorldModel feed the robot action vector directly into the latent predictor. DINO-WM trains its transition model on frozen DINOv2 spatial patch features instead of learning an encoder from scratch.

Freezing pretrained visual patches directly addresses sample scarcity in robotics. Robot action logs are slow and costly to gather. General visual featu

## Source: `research/deep-surveys/normalizing-flows-for-world-models.md`

---
title: "When Two Futures Are Possible, Averaging Them Creates an Impossible Blurry Middle"
slug: "normalizing-flows-for-world-models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# When Two Futures Are Possible, Averaging Them Creates an Impossible Blurry Middle

Diffusion and flow-matching models draw sharp images and clips. Yet they cannot cheaply tell a planner how probable one candidate state really is. Normalizing flows restore exact one-pass probability density by keeping every layer invertible. This survey traces the CIS 6280 normalizing-flows special topic from triangular Jacobians to STARFlow and NFWM.

Verified local sources:
- `raw-material/extracted/special-topic-normalizing-flows-world-models.txt`
- `papers/CATALOG.md`
- `papers/findings-ledger.json`
- `data/exports/lab-verification-results.json` (`lab07_normalizing_flow_ood_likelihood`)

## Iterative Diffusion Models Draw Sharp Frames Yet Cannot Cheaply Score Whether a Planned State Is Real

A world model inside a planner must do more than draw crisp pictures. Suppose an optimizer proposes a candidate next state $x_{t+1}$ given history $h_t$ and action $a_t$. The planner needs its exact log-likelihood $\log p_\theta(x_{t+1} \mid h_t, a_t)$.

Without that score, the planner cannot separate a genuine physical outcome from an out-of-distribution invented state. Diffusion and flow-matching models sample by integrating an ordinary or random-noise differential equation across many steps.

Computing an exact continuous log-likelihood through those models requires costly trace estimation across the full path. That cost is too slow inside a live search loop. Planners therefore lose a direct numerical guard against simulator exploits.

The root limit is information access. The model holds an implicit density over future states, yet cannot read out exact probabilities in one pass.

## Triangular Jacobians Turn Exact Continuous Probability Scoring Into a Single Fast Pass

Normalizing flows map complex data directly to a simple Gaussian base distribution through a stack of invertible functions. By the change-of-variables rule, exact log-likelihood equals the base Gaussian log-density plus the log absolute determinant of the first-derivative matrix.

For a general dense matrix, computing a determinant takes cubic time. Cubic time is far too slow for images or video frames.

Architectures such as Real NVP, MAF, and sequential attention-based flows, solve this with a structural rule. They design every invertible block to have a triangular first-derivative matrix.

The determinant of any triangular matrix is simply the product of its diagonal entries. Multiplying diagonal entries takes linear time in one forward pass.

That design gives exact continuous log-likelihood without iterative trace estimation. It also preserves an exact two-way map between data frames and Gaussian noise.

## Sharp Natural Images Sit on Thin Manifolds That Cause Naive Continuous Flows to Blow Up

Natural images do not fill the full high-dimensional pixel space. They sit on thin, low-dimensional manifolds inside it. When an exact continuous flow fits sharp data directly, it tries to pack infinite probability density onto those thin surfaces.

Training gradients then blow up, and the learned density turns unstable. The CIS 6280 special topic shows how modern flows fix this with two paired steps.

First, training adds a calibrated amount of noise to the input images. That spreads the target distribution smoothly across full space.

Second, at generation time, the model runs a Tweedie denoising step at the output. That step strips away the small added noise cleanly.

This pairing stabilizes likelihood training while keeping exact invertible density evaluation on the noise-augmented space. A disproof test removes calibrated noise augmentation on high-resolution images and checks whether training log-likelihood diverges.

## Sequential Attention Flows Match Diffusion Visual Quality Without Giving Up Exact Density

For years, normalizing flows trailed diffusion models in visual quality. Simple coupling layers had weak expressive capacity. TARFlow and STARFlow replace small convolutional couplings with sequential attention blocks.

STARFlow stacks three or more alternating sequential attention blocks. Every image patch attends across the image while keeping the full first-derivative matrix strictly triangular.

The empirical milestones in the 90-slide special topic show

## Source: `research/deep-surveys/spatial-3d-4d-pointworld-and-geometry.md`

---
title: "A Model That Predicts Flat Pixels Forgets What Was Behind the Camera When It Turns Around"
slug: "spatial-3d-4d-pointworld-and-geometry"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Model That Predicts Flat Pixels Forgets What Was Behind the Camera When It Turns Around

A camera image is only a flat 2D projection of a 3D physical scene. When a world model predicts only 2D pixels, turning the camera around makes rooms drift out of place. This survey traces Lectures 15 and 16 and the World Labs taxonomy from static 3D geometry to 4D point forecasting.

Verified local sources:
- `raw-material/extracted/lecture-15-3d-4d-representations.txt`
- `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt`
- `raw-material/resources/fetched/marble-world-labs.txt`
- `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
- `data/exports/lab-verification-results.json` (`lab03_spatial_3d_loop_closure`)

## Flat Pixel Predictors Lose Room Alignment the Moment a Camera Orbits Back to Where It Started

Lecture 15 starts with a strict geometric boundary. Every 2D image frame is a camera projection $P_{\text{cam}} = K[R \mid t]$ of a 3D scene. That flat projection mixes camera movement, occlusion, lighting, and true shape into one pixel grid.

When a 2D video model predicts one frame at a time without 3D memory, small projection errors add up at every turn. As the camera orbits `360` degrees and returns to its starting angle, objects no longer line up.

The model violates the boundary constraint of a rigid 3D space. Lab 03 (`lab03_spatial_3d_loop_closure`) measures this exact loop-closure drift numerically.

An unanchored 2D frame-by-frame rollout ends a `360`-degree orbit with `11.21` pixels of reprojection error. Anchoring the rollout to persistent 3D points cuts that error to `1.02` pixels. That is a `10.96x` reduction in drift.

This claim would be disproved if a purely 2D causal video model kept sub-pixel loop closure across arbitrary `360`-degree orbits without 3D coordinates or infinite frame history.

## Every 3D Format Trades Fast View Rendering Against Exact Collision Geometry

Lecture 15 compares five static 3D formats used to store scene structure. Depth maps and pointmaps store 3D coordinates directly per pixel. That layout makes them easy to predict from camera frames.

Triangle meshes store explicit flat surfaces for contact physics. Sparse voxels and signed distance fields store volumetric occupancy and distance to the nearest surface.

Neural Radiance Fields, or NeRFs, model a scene as a continuous function rendered by marching rays through volume density. 3D Gaussian Splatting, or 3DGS, replaces slow ray marching with explicit 3D ellipsoids drawn by fast tile rasterization.

Each format faces a direct engineering trade-off. Fast rasterization renders novel camera views at high frame rates. Meshes and signed distance fields instead support exact collision checks directly.

## Static 3D Maps Freeze Moving Scenes and Still Hide Mass and Friction

Real rooms do not stay frozen while a robot acts. Lecture 15 extends static 3D maps into dynamic 4D formats that track how geometry changes over time.

Common dynamic forms include persistent 3D point trajectories, dense 3D scene flow, and canonical deformation fields. Systems using these forms include D-NeRF, 4DGS, MoSE3, and neural deformation-gradient fields.

Even exact 4D surface motion leaves key physical properties hidden. Two identical-looking boxes can behave very differently when pushed because their interiors differ.

Lecture 15 lists six physical variables that geometry alone does not reveal: mass, inertia, friction, restitution, elasticity, and viscosity. The root limit here is missing information. Visual geometry shows where surfaces move after contact, not the hidden mass or friction that governs future force responses.

## Feed-Forward 3D Regressors Recover Room Geometry in One Pass Instead of Slow Per-Scene Fitting

Early 3D methods such as classic NeRF and 3DGS needed minutes or hours of per-scene gradient fitting for every new room. That waiting limit made them too slow for live robot perception and online world modeling.

Lecture 16 traces the move to feed-forward 3D geometry regressors. Models such as DUSt3R, VGGT, VGGT-$\Omega$, and CUT3R predict relative or metric 3D pointmaps straight from multi-view images in one forward pass.

Removing per-scene fitting drops geometry re

## Source: `research/deep-surveys/world-action-models-and-executable-code-wms.md`

---
title: "Waiting for a Full Video Frame to Render Makes a Robot Slip Before It Can React"
slug: "world-action-models-and-executable-code-wms"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Waiting for a Full Video Frame to Render Makes a Robot Slip Before It Can React

A robot arm or humanoid cannot pause for one second between motor commands without losing balance. Yet gathering real robot teleoperation data is slow and costly. This survey traces Lectures 17, 18, and 19 across surrogate simulators, fast World-Action Models, and executable code world models.

Verified local sources:
- `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt`
- `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt`
- `raw-material/extracted/lecture-19-llms-as-world-models.txt`
- `raw-material/resources/fetched/openvla.txt`
- `raw-material/resources/fetched/dreamzero.txt`
- `raw-material/resources/fetched/daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`
- `data/exports/lab-verification-results.json` (`lab04_wam_latency_sim2real`)

## Physical Robots Operate Under Strict Control Clocks Where Delayed Commands Cause Loss of Balance

Lecture 17 examines how real robots act under joint encoders, inertial sensors, and tactile contact. All of these signals run inside tight control clocks. When rigid-body equations are known well, classical receding-horizon Model Predictive Control runs at high rates.

For example, MIT Cheetah 3 optimizes foot forces directly inside a fast control loop. When dynamics are hard to write down or contact switches abruptly, training straight on hardware is too slow and risks damage.

Offline simulators and differentiable GPU surrogate models speed up policy training sharply. On the Unitree G1 humanoid, SuperMimic reaches a `64x` imagined-step comparison against proximal-policy world models.

System identification and domain randomization narrow the simulation-to-reality gap. Even then, real hardware keeps discontinuous contact modes, actuator compliance, and `50` to `100 ms` loop delay. Those limits come from physical movement speed and delayed feedback.

## Pure Robot-Action Policies Run Out of Teleoperation Data Whenever Surfaces or Objects Shift

Lecture 18 compares Vision-Language-Action policies, or VLAs, against World-Action Models, or WAMs. VLAs include RT-2, OpenVLA, $\pi_0$, $\pi_{0.5}$, $\pi_{0.7}$, and GR00T N1.5. They map camera frames and text directly to motor actions.

VLAs run quickly at test time, typically under `200 ms`. They perform well inside their training demonstrations. Their main limit is sample support.

VLAs train mostly on teleoperated robot action logs. Gathering those logs requires human operators and physical robots.

Because teleoperation sets are tiny next to internet video, pure VLAs struggle under physical shifts. When surface friction, lighting, or object shapes change outside recorded demonstrations, action accuracy drops.

## Co-Training Future Video With Motor Actions Transfers Physical Dynamics From Abundant Video

World-Action Models include DreamZero, UWM, DreamDojo, DreamGen, VERA, Fast-WAM, and LingBot-VA. They change the training objective. Instead of learning only an action head from scarce robot logs, they co-train future visual or spatial prediction alongside motor actions.

Abundant unlabeled video data shapes the shared internal representation of how objects fall, slide, and collide. Scarce robot teleoperation data then only needs to link that physical representation to motor commands.

This directly relieves the sample-support limit without needing millions of new teleoperated robot hours. A direct disproof test trains two identical networks on the same robot logs.

One network uses video co-training and the other does not. Both are then tested under shifted friction or novel objects. If video co-training did not improve generalization, WAMs would add no gain over plain VLAs.

## Pausing to Render Full Video Frames Injects Fatal Dead Time Into Live Robot Control

Co-training on video gives a WAM strong physical knowledge. However, running full video generation inside the live control loop creates a severe waiting limit.

Lecture 18 reports that a synchronous imagine-then-act WAM takes `810 ms` per action decision. While the GPU spends `810 ms` rendering future frames, the real robot keeps moving under stale commands.

Lab 04 (`lab04_wam_latency_sim2real`) measures this waiting failure under a
