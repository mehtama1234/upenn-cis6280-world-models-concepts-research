# upenn-cis6280-world-models-concepts-research — How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators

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

Off-center hits create an impulse $J$ that changes both straight-line speed $\Delta v$ and spin $\Delta \omega$. Sliding follows Coulomb friction $|j_t| \le \mu j_n$. The solver enforces contact rules across `10` multi-contact iterations.

Large time steps let solid shapes pass straight through each other before contact fires. Splitting one `100 ms` control tick into ten `10 ms` substeps enforces physical boundary constraints. Removing those substeps lets the pusher tunnel through the T-block, which tests why substepping is required.

## Even Detailed Physics Engines Miss Hidden Friction, Bending, and Sensor Noise

Even with ten substeps per tick, a simulator does not match a real robot table. Lecture 3 lists five structural causes of this simulation-to-reality gap. First, real cameras and joint sensors always carry measurement noise.

Second, hidden properties such as mass distribution and surface friction are hard to measure from video alone. Third, rigid-body math treats objects as perfectly stiff. Real rubber pads and plastic parts instead bend slightly on impact.

Fourth, real hardware suffers `50` to `100 ms` of sensing and motor loop delay. Fifth, physical contact creates sharp mode switches between sticking, sliding, and free flight. A tiny error in angle before impact can flip which way a block tips.

These five limits stem from missing parameter information and sharp boundary constraints at contact. A test comparing simulated and real pushes immediately exposes whether unmodeled friction or delay causes divergence.

## Comparing Consecutive Position Readings Recovers Speed That a Single Frame Hides

Lecture 4 defines State-Space Models, which track a hidden physical state $s_t$ over time. A state is Markov when it holds every fact needed to predict the next step without older history. By contrast, a learned vector $z_t$ summarizes recent frames when the true Markov state is unknown.

One camera frame shows where a sliding puck sits. It does not show how fast the puck moves. Lecture 4 proves noise-free observability using the observability matrix $\mathcal{O}_H$.

When $\text{rank}(\mathcal{O}_H) = n$, where $n$ counts the state variables, a short chain of readings uniquely recovers the full hidden state. In one-dimensional motion with position and speed, $n = 2$.

One position reading leaves speed unknown. Two consecutive position readings give the distance moved in one step. When there is no noise, that difference recovers hidden speed exactly.

If sensors had zero noise and measured every coordinate and speed directly, one frame would already be Markov. Comparing a one-frame controller against a two-frame estimator on a moving puck tests whether hidden speed drives tracking error.

## Blending What Physics Expects With What Sensors Just Saw Beats Either Signal Alone

Real sensors carry noise, so subtracting two noisy positions makes speed error worse. Lecture 4 and the handwritten notes derive the exact Kalman filter for Linear-Gaussian State-Space Models. A Kalman filter repeats two steps. It predicts the next state from motion equations, then corrects that guess with the new sensor reading.

The handwritten notes work through a concrete 1D example with position and hidden speed. Before the new reading arrives, predicted uncertainty links position and speed with cross-covariance $P_{vp}^- = 1$. That link produces a Kalman gain vector $K_1 = [3/4, 1/4]^T$.

When a position-only reading arrives, the filter shifts its position guess by `3/4` of the surprise. It also shifts its hidden speed guess by `1/4` of that same position surprise. Even though the sensor never measured speed, shared uncertainty updates speed automatically.

Lab 05 (`lab05_kalman_belief_filter`) tests this information limit directly. Trusting raw noisy position readings yields a root-mean-square error of `0.4507`. Running an open-loop rollout without sensor corrections drifts badly to `3.3985`.

Combining prediction and correction in a closed-loop Kalman filter cuts the error to `0.2208`. That beats raw sensing by more than half. It beats open-loop rollout by more than fifteen times. If process noise were zero and starting speed were exact, open-loop rollout would not drift.

## Exact Linear Filters Break Down Once Observations Become Raw Camera Pixels

The Kalman filter is exact only inside five strict assumptions listed in Lecture 4. First, the chosen state vector must truly satisfy the Markov rule. Second, real robot contact and rotation follow nonlinear equations rather than straight-line matrix updates.

Third, camera images are nonlinear projections of 3D scenes, not linear sums of object coordinates. Fourth, a Gaussian belief has only one peak. When an object might tip left or right, a single peak blurs two valid branches together.

Fifth, wear, battery drop, and changing floor friction cause time-varying parameter drift. The local lecture decks establish exact belief filtering for Linear-Gaussian and discrete hidden Markov models.

They do not establish exact closed-form inference for high-dimensional nonlinear image streams. That boundary forces later lectures to build neural latent world models.

---

---
id: domain_synthesis:foundations-simulators-and-belief-inference
title: "Why Tracking Hidden State Requires Closed-Loop Belief Inference"
source: "research/deep-surveys/foundations-simulators-and-belief-inference.md"
source_sha256: "0b7bce7652699768ea4e28186b96888625df88550e916e1f4ddde89dcfa4a271"
inspection_scope: "complete_source_read"
fundamental_limit: "information"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Tracking Hidden State Requires Closed-Loop Belief Inference

A single camera frame never shows velocity, mass, or surface friction. Acting on raw noisy readings makes control jittery and blind to momentum. Running an open-loop physics model without fresh readings lets small errors compound into huge drift.

This brief draws on CIS 6280 Lectures 1–4 and handwritten linear-Gaussian state-space notes. It explains why closed-loop belief inference bounds error below both raw sensing and blind simulation.

## Why do raw sensor snapshots fail to capture physical state?

Real environments are partially observable. A camera or position encoder reports a noisy measurement, not the full hidden state governing future motion.

Differentiating two consecutive noisy position readings amplifies measurement jitter sharply. Raw finite differences produce wildly inaccurate speed estimates.

Waiting for a physical collision before updating an estimate fails on irreversible tasks. An agent needs a running probability belief over hidden variables before acting.

## Why does cross-covariance update hidden velocity from position alone?

A linear-Gaussian state-space model (LGSSM) pairs a forward dynamics step with a measurement update. Observability rank proves that a sequence of partial readings recovers unobserved variables such as velocity.

During prediction, the filter projects both the state mean and its uncertainty covariance forward. Position uncertainty and velocity uncertainty become correlated through the motion equations.

When a noisy position reading arrives, the filter computes the surprise between predicted and measured position. The Kalman gain weights prediction uncertainty against sensor noise.

In Lecture 4, `K1 = [3/4, 1/4]^T` uses that cross-covariance directly. A position-only measurement corrects hidden velocity automatically.

## Why do open-loop physics simulators drift away from reality?

An unanchored simulator predicts the next state using only internal equations and motor commands. Every tiny mismatch in drag, mass, or process noise accumulates step after step.

Executable physics simulators face five sim-to-real gap sources. These are sensing noise, unknown parameters, rigid-body approximations, 50–100 ms loop lag, and sharp contact jumps.

Without live sensor feedback, the state estimate never receives a correction. This creates an `information` limit: open-loop compute cannot replace missing measurements.

## Why does the verification lab confirm closed-loop filtering beats both extremes?

In `lab05_kalman_belief_filter` (`data/exports/lab-verification-results.json`), an agent tracks position under noisy measurements and drag mismatch:

- **Raw noisy sensing:** `0.4507` position RMSE.
- **Open-loop physics rollout:** `3.3985` position RMSE as unanchored errors compound.
- **Closed-loop Kalman belief filter:** `0.2208` position RMSE.

Blending dynamics predictions with fresh measurements cuts error roughly in half versus raw sensing. It also reduces error by more than 15x compared to blind rollout.

## Why does exact Gaussian belief filtering break on real robot contacts?

Exact Kalman recursion assumes linear dynamics, additive Gaussian noise, and one unimodal belief curve. Real physical scenes violate all three assumptions regularly.

Sharp contact-mode switches, such as a wheel hitting ice, split future motion into distinct slip regimes. High-dimensional camera frames also lack closed-form linear emission equations.

Tracking hidden state from raw video requires learned neural encoders or multimodal density models. Those extensions trade closed-form exactness for visual expressivity.

## Why does this transfer to warehouse rovers and how can it be disproved?

Consider a warehouse rover with `0.45 m` wheel-odometry jitter carrying shifting loads over 60 steps. Open-loop dead reckoning drifts because unknown load drag accumulates every tick.

A closed-loop filter bounds position error across the run. However, hitting an icy patch creates nonlinear multimodal slip that breaks linear Gaussian filters.

This claim would be disproved if an open-loop rollout matched or beat a closed-loop Kalman filter under process noise and drag mismatch. Lectures 1–4 do not establish exact closed-form inference on raw video without neural encoders.
