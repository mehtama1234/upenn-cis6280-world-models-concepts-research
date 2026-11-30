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

- **Strong:** Identifies that unmeasured street factors create an information gap where one route produces multiple plausible arrival outcomes, so predicting conditional odds per route preserves risk instead of collapsing to a misleading average.
- **Partial:** Suggests predicting a range of arrival times for safety, but does not tie the need for odds back to hidden, unmeasured variables missing from the observed history.
- **Misconception:** Assumes that predicting a single average arrival time is enough because the model just needs more training data to become exact, ignoring irreducible partial observability.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **History (h_t)** | The record of past observations up to time t and past actions before time t, kept separate from the candidate next action whose consequence we want to predict. |
| **Latent predictive state (z_t = E_theta(h_t))** | A learned compact summary encoded from history that carries forward what prediction needs without storing every raw detail. |
| **Conditional future distribution p_theta(Y_{t+1:t+H} | z_t, a_{t:t+H-1})** | The model's assigned odds over a future target sequence given the current summary and a supplied sequence of candidate actions. |
| **Negative log-likelihood (NLL)** | The training score that gives a small penalty when the model assigned high odds to the future that actually happened and a large penalty when it assigned low odds. |
| **Forward vs. inverse model** | A forward model predicts the next outcome from the current state and action, while an inverse model picks an action to reach a desired outcome (which can be ambiguous when multiple moves work). |

### Evidence Boundaries

- **Boundaries:** The lecture unifies historical lineages and defines the probabilistic interface and NLL objective across one-step and horizon-H targets; it explicitly notes that a sequence target does not by itself imply recursive rollout or autoregressive factorization, and defers how environments generate rollouts and how exact Bayesian state filtering works to Lectures 3 and 4.
- **Verification script:** `none`
- **Source spans:**
  - Pages 4-16: Early convergence — Craik (1943) small-scale internal surrogates, Tolman (1948) cognitive maps and latent learning, Wiener (1948) feedback vs world model boundary, Bellman (1957) dynamic programming transitions, Kalman (1960) latent state vs noisy observation, and Conant & Ashby (1970) Good Regulator Theorem.
  - Pages 17-30: Symbolic operators (Shakey/STRIPS 1971), System Identification (estimating dynamics from input-output data), MPC (1978), Johnson-Laird (1983), Neural System ID & Dyna (1990), Schmidhuber (1990) differentiable environment model, Jordan & Rumelhart (1992) distal teacher via forward-model Jacobian, SLAM (1985-2006), and PILCO (2011) uncertainty-aware rollouts in 17.5 seconds of real interaction.
  - Pages 31-40: Deep predictive models — Oh et al. (2015) action-conditioned video and E2C (2015) latent dynamics, Finn et al. (2016), Ha & Schmidhuber (2018) V-M-C, GQN (2018), PlaNet/Dreamer (2019-20), MuZero (2020) task-relevant prediction, JEPA (2022) representation prediction, NeRF (2020) static scene boundary, Genie 3 (2024-25), and Marble (2024-25).
  - Pages 42-57: Neural building blocks — tensor shapes, affine + nonlinearity necessity, backpropagation, and architecture tradeoffs (MLP, CNN spatial encoder without time, RNN recurrent memory, Transformer self-attention).
  - Pages 58-80: Probabilistic world-model formulation — random variable Y vs realized y, discrete softmax vs continuous Gaussian outputs, NLL objective, encoder-predictor-readout pipeline, action-free / supplied-action / joint world-action interfaces, and the blue-block push worked example comparing one-step vs direct sequence losses.
