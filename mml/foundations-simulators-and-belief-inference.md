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
