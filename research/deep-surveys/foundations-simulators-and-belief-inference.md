# Why Physical Agents Need Closed-Loop Belief Inference Rather Than Open-Loop Rollouts

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `raw-material/extracted/lecture-01-world-models-overview.txt` (63 slides)
  - `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt` (81 slides)
  - `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt` (64 slides)
  - `raw-material/extracted/lecture-04-state-space-models.txt` (56 slides)
  - `raw-material/extracted/lecture-04-lgssm-handwritten-notes.txt` (3 pages)

**Why does an agent running an open-loop physics rollout drift away from reality even when it starts from a known state, and how does closed-loop belief filtering recover hidden variables from noisy measurements?**

## 1. Why Agents Need an Internal Simulator (Lectures 1–2)
Lecture 1 contrasts reversible digital software environments (where edits can be rolled back and checked with unit tests) against physical robotics (partial camera views, irreversible contact, and loop delay). Using the cup-and-tower failure (`reach -> contact -> collapse -> feedback`), it bounds purely reactive control (Rodney Brooks) and organizes world modeling around **Representation**, **Prediction**, and **Interaction**.

Lecture 2 traces five historical lineages (Craik 1943, Tolman 1948, Wiener 1948, Bellman 1957, Kalman 1960, Conant & Ashby 1970, Shakey/STRIPS, System ID, MPC, Dyna, Schmidhuber 1990, SLAM, PILCO, World Models 2018, PlaNet/Dreamer, MuZero, JEPA, Genie 3, Marble) into one unified probabilistic formulation: encode history $h_t = (o_{\le t}, a_{<t})$ into latent state $z_t = E_\theta(h_t)$ and predict conditional future distributions $p_\theta(Y_{t+1:t+H} \mid z_t, a_{t:t+H-1})$.

## 2. Inside Executable Physics Simulators and the Sim-to-Real Gap (Lecture 3)
Lecture 3 dissects a single PushT `env.step(action)` in Gymnasium + Pymunk:
- Relative target $p^\star = p_t + 100 a_t$ on a `10 Hz` control clock divided into $K=10$ physics substeps of $dt = 10\text{ ms}$, driven by PD feedback $a_{\text{cmd}} = k_p(p^\star - p) - k_d v$.
- Semi-implicit Euler integration, broad/narrow contact detection, off-center impulses $J \to (\Delta v, \Delta \omega)$, Coulomb friction $|j_t| \le \mu j_n$, and 10 multi-contact solver iterations.
- Diagnoses five structural sources of the **sim-to-real gap**: sensing noise, parameter non-identifiability, rigid-vs-compliant model form mismatch, `50–100 ms` loop delay, and discontinuous contact-mode boundaries.

## 3. State-Space Models and Exact Belief-State Inference (Lecture 4 + Handwritten Notes)
Lecture 4 formalizes State-Space Models (SSMs) with Markov state $s_t$ vs. contextualized representation $z_t$:
- Proves noise-free observability ($\text{rank}(\mathcal{O}_H) = n$, where two position measurements recover hidden velocity).
- Derives the exact Kalman predict-correct recursion for Linear-Gaussian SSMs (LGSSMs), illustrated by the worked 1D cross-covariance example ($P_{vp}^- = 1 \implies K_1 = [3/4, 1/4]^T$, updating hidden velocity from a position-only measurement).
- In `lab05_kalman_belief_filter`, closed-loop Kalman belief filtering cuts position RMSE to `0.2208` compared to `0.4507` for raw noisy sensing and `3.3985` for open-loop rollout.
- Names five explicit LGSSM limits: Markov sufficiency, nonlinear dynamics, nonlinear image observations, single-peak Gaussian collapse over multi-branch futures, and time-varying drift.

## 4. What Evidence Does Not Establish
Local lecture decks establish exact belief filtering for Linear-Gaussian and discrete HMM systems, while explicitly bounding them away from high-dimensional nonlinear image observations where approximate variational or neural latent inference is required.
