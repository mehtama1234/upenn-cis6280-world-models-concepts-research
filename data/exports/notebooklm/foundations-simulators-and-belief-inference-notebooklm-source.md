# upenn-cis6280-world-models-concepts-research — How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators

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

---

# How an Agent Tracks Hidden Reality From Noisy Clues and Imperfect Simulators

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** clue, guess, hidden, blend, drift

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a robot know how fast an object is moving when its camera only shows shaky single snapshots?

A single camera snapshot never shows hidden speed or friction, and waiting to bump into a tower before reacting causes irreversible collapse. Guessing purely from a physics model without fresh readings lets tiny errors build into huge drift. Blending each predicted step with every new noisy clue tracks hidden motion cleanly. This clean blend breaks down when real contact jumps sharply or when two very different futures could both happen.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Instead of acting purely on the latest noisy observation or rolling out an open-loop physics simulator blindly, state-space belief filters (such as the Kalman filter for LGSSMs) maintain a running probability belief over hidden state variables, predicting forward through dynamics and correcting via cross-covariance gain on every measurement.
2. **Why it helps:** Tracking cross-covariance between observed position and hidden velocity lets a position-only measurement update velocity automatically (e.g., K1 = [3/4, 1/4]^T in Lecture 4), bounding drift far below both raw sensor noise and open-loop simulation.
3. **Why that matters:** Partial observability creates an information limit: raw snapshots omit hidden state (velocity, contact friction), while unanchored open-loop simulators drift away from reality under process noise and the five sim-to-real gap sources.
4. **Simple picture:** Picture tracking a submarine using occasional fuzzy sonar pings: between pings you project its last known speed forward, and each new ping nudges both your estimated spot and your estimated heading.
5. **What would disprove it:** If an open-loop physics rollout with zero sensor feedback matches or beats a closed-loop Kalman belief filter on position and velocity RMSE under realistic process noise and drag mismatch, then closed-loop belief updating is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Catching a fly ball in twilight by blending your mental guess of its arc with every brief glimpse against the sky.
- **Where the analogy breaks:** A human outfielder relies on intuitive eye-hand tracking, whereas an LGSSM Kalman filter assumes linear transitions, additive Gaussian noise, and one unimodal bell curve—failing on sharp discontinuous contacts or multimodal image observations.
- **Boundary / counterexample:** Exact LGSSM belief filtering fails when transitions are nonlinear, observations are raw images, contact modes switch discontinuously, or future uncertainty splits into multiple distinct modes.
- **Transfer puzzle:** A warehouse rover measures only its wheel-odometry position with noisy 0.45 m jitter while carrying shifting loads that change true drag. One team runs open-loop dead reckoning from motor commands; another blends motor predictions with noisy position pings. *Which team bounds position error over a 60-step run, and what happens if the rover suddenly hits an icy patch that splits its motion into two sharp slip regimes?*
  - *Strong answer:* Selects the closed-loop belief filter because open-loop dead reckoning accumulates drag/process drift (information limit) while filtering beats both raw noise and open-loop drift; warns that sudden discontinuous slip regimes violate linear unimodal Gaussian assumptions.
  - *Common misconception:* Claims knowing the exact motor commands makes open-loop rollout more accurate than blending in noisy sensor readings.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **State-Space Model (SSM) & Observability** (Linking hidden physical state to noisy clues so multi-step readings recover what is unseen), **Kalman Predict-Correct Recursion** (Blending a forward motion guess with each fresh clue to update hidden speed and position), **Five Sim-to-Real Gap Sources** (Sensing noise, unknown parameters, rigid-body approximations, 50-100 ms lag, and sharp contact jumps)
- **Source:** `research/deep-surveys/foundations-simulators-and-belief-inference.md` (SHA-256: `0b7bce7652699768…`)
- **What proof does not establish:** Grounded in CIS 6280 Lectures 1–4 and handwritten LGSSM notes; exact closed-form belief inference does not extend directly to raw high-dimensional video without learned neural encoders.
