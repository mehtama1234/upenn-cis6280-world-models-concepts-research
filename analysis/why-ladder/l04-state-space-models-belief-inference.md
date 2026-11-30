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

- **Strong:** Explains the predict-correct loop using coupled dynamics and cross-uncertainty to update hidden charge/temperature from voltage surprises, and states that if temperature leaves no trace in voltage, it fails observability and remains permanently ambiguous.
- **Partial:** Describes averaging multiple voltage readings to reduce sensor noise, but misses how dynamics couple hidden variables to observed ones or why uncoupled variables cannot be recovered.
- **Misconception:** Assumes a single instantaneous voltage reading is enough to read off all hidden internal states directly once sensor noise is filtered out.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Markov world state (s_t)** | A complete internal state summary such that, once known along with the next action, earlier states add no extra information for predicting the next state. |
| **Observability matrix (O_H)** | The stacked linear sensor-and-dynamics test checking whether a noise-free window of observations uniquely determines the starting hidden state (requires full column rank n). |
| **Kalman filter (predict-correct recursion)** | The exact closed-form Gaussian belief update that propagates mean and covariance through linear dynamics, then corrects both using the innovation residual weighted by the Kalman gain K = P^- C^T S^-1. |
| **Cross-covariance (P_vp^-)** | The off-diagonal link measuring how predicted position error and velocity error move together, which enables a position-only sensor to update the hidden velocity estimate. |
| **Sequence negative log-likelihood (NLL)** | The learning objective summing normalized prediction error (nu_t^T S_t^-1 nu_t) and predictive width (log |S_t|) across the Kalman forward pass, optimized via direct gradients or EM. |

### Evidence Boundaries

- **Boundaries:** The lecture derives exact recursive inference and marginal-likelihood learning for LGSSMs (and finite-sum filtering for HMMs) while explicitly bounding where exact Kalman filtering breaks down: non-Markov state choices, nonlinear contact/image maps, and multimodal futures where a single Gaussian places its mean on an implausible trajectory.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3-12: Simulator state s_t vs camera observation o_t, Markov state vs contextualized representation z_t, SSM three probability laws, LGSSM linear-Gaussian equations, and the 1D position-velocity example (A, B, C matrices) plus the three operations (Model, Inference, Learning).
  - Pages 13-17: Structural ambiguity vs estimation uncertainty, noise-free observability test, 1D two-observation proof (rank(O_2) = 2), and general observability matrix O_H full column rank condition.
  - Pages 18-36: Generic Bayesian predict-correct recursion, exact Kalman filter derivation (mean propagation, covariance AP A^T + Q, joint state-observation Gaussian, optimal gain K_KF = P^- C^T S^-1 via zero cross-covariance residual r, and posterior update; also mirrored in lecture-04-lgssm-handwritten-notes.txt).
  - Pages 37-39: Worked numerical 1D position-velocity example showing how nonzero off-diagonal cross-covariance P_vp^- = 1 yields K_1 = [3/4, 1/4]^T so a position-only observation o_1 = 5/2 updates velocity mean from 2 to 9/4.
  - Pages 40-55: Marginal likelihood learning via forward Kalman pass (balancing nu_t^T S_t^-1 nu_t vs log|S_t|), direct gradient differentiation vs EM, discrete Hidden Markov Model (HMM) finite-sum filtering, and the 5 explicit SSM/LGSSM boundaries (Markov sufficiency, nonlinear dynamics, nonlinear image observations, unimodal Gaussian merging modes, and time-varying parameters).
