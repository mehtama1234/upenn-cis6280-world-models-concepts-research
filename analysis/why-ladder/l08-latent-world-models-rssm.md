# Latent World Models: RSSM, PlaNet, and Compact Imagined Rollouts

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l08-latent-world-models-rssm`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-08-latent-world-models.txt`
- **SHA-256:** `e20fdfc95a17c014a2b9f3c531e8ec66290bef56bae46dd4c5bb6b5186a2b9ad`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Latent world models extend static observation encoders into action-conditioned temporal predictors that roll forward in compact code space—spanning deterministic latent dynamics (TD-MPC, V-JEPA 2-AC, LeWorldModel), probabilistic recurrent state-space models (World Models MDN-RNN and PlaNet/Dreamer RSSM splitting deterministic memory h_t from stochastic state u_t with history-conditioned posterior q(u_t | h_t, e_t) and prior p(u_t | h_t)), and discrete-token autoregressive Transformers (IRIS, Photon-1)—trained with multi-step rollout losses and updated by real observations when available.
2. **Why it helps:** Separating recurrent memory from a stochastic latent state lets a model track hidden velocity and represent multiple plausible futures without decoding full images at every step, while training with multi-step rollout targets and updating the state via the posterior when real observations arrive curbs error growth between teacher-forced training and open-loop imagination.
3. **Why that matters (`feedback_or_delay` limit):** During an imagined rollout, real sensor feedback is absent and the model must feed its own generated predictions back as inputs; even a tiny one-step bias (g = 1.08, one-step error 0.160) compounds exponentially into a 5.823 error by step 12 (e_{t+1} = g e_t + (g - 1) x_t) unless bounded by multi-step consistency, validated horizons, and fresh observation updates.
4. **Simple picture:** Walking across a room with your eyes shut: each blind step starts from where you think your last foot landed, so a small drift on step one snowballs by step twelve until you open your eyes and reset your position from what you actually see.
5. **Disproof test:** Hold out entire episodes (not adjacent frames) and compare one-step teacher-forced error against open-loop H-step rollout error starting from the same initial prefix and actions: if multi-step rollout training or RSSM posterior resets fail to reduce H-step drift compared with single-step teacher forcing, or if a model with a single-frame encoder cannot separate two clips that end in the exact same image from opposite motion directions, the latent state is missing essential temporal feedback.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `memory`, `drift`, `blind`, `reset`, `step`
- **Question & purpose:** Why can a model that predicts one step ahead accurately still drift wildly when it imagines twelve steps into the future without looking at the real world?
- **Plain answer:** Predicting one step ahead during practice is easy because the learner gets the true past at every step. When imagining ahead blind, however, no real pictures arrive. Each predicted step feeds back into the next guess, so small mistakes pile up and cause rapid drift. A strong internal model keeps a running memory of past motion alongside uncertain branches for what might happen next. Whenever a real picture finally arrives, it uses that clue to reset its belief and erase the accumulated drift.
- **Answer-changing condition:** If the initial code drops motion clues from earlier frames, or if the model is queried on actions outside its training experience, even a multi-step memory and reset rule cannot predict the right future.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Dead reckoning on a boat in thick fog: you estimate each minute's position by adding your speed to your last estimate, so a tiny compass bias builds into miles of drift until a lighthouse sighting lets you reset your map.
- **What the analogy does NOT preserve:** A boat navigator already knows the exact state variables (latitude, longitude, heading) and the physics of compass drift, whereas a latent world model must simultaneously invent the compressed code space, prevent that code from collapsing to a constant during joint training, and pay serial computation cost when generating discrete tokens inside each frame.
- **Unfamiliar transfer puzzle:** A warehouse team trains a neural simulator to forecast robot arm positions one step ahead using true sensor readings at every training step. On held-out single steps the error is tiny, yet when rolled out for 15 steps to test a pick-and-place move, the simulated arm flies off the table. Why did single-step training fail, and what two changes fix it?
- **Same mechanism:** Teacher forcing always feeds ground-truth states during training, hiding the distribution shift of free-running open-loop rollout where each step's error feeds back into the next step; adding multi-step rollout training (as in V-JEPA 2-AC's two-step rollout loss) and resetting the inferred state whenever real sensor readings arrive directly address this feedback gap.

### Transfer Rubric

- **Strong:** Identifies the training-rollout mismatch (teacher forcing vs. free-running rollout) and compounding error when predictions feed back without real sensor resets; recommends multi-step rollout consistency during training plus periodic state resets from real observations and validating on held-out full episodes.
- **Partial:** Notes that errors accumulate over 15 steps, but does not distinguish teacher-forced training from open-loop rollout or explain how observation resets and multi-step rollout losses mitigate drift.
- **Misconception:** Assumes the single-step model simply needs a bigger neural network or more random sampling noise to stop open-loop drift.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **RSSM (Recurrent State-Space Model: PlaNet / Dreamer V1–V3)** | A latent dynamics model that pairs deterministic recurrent memory h_t = f_theta(h_{t-1}, u_{t-1}, a_{t-1}) with a stochastic state u_t, sampling from posterior q_phi(u_t | h_t, e_t) when observations arrive and from prior p_theta(u_t | h_t) during blind imagination. |
| **Teacher Forcing vs. Autoregressive Rollout** | Teacher forcing feeds recorded ground-truth codes at every training step, whereas free-running rollout feeds the model's own generated codes back as inputs without future observations. |
| **Deterministic vs. Probabilistic Latent World Models (TD-MPC, V-JEPA 2-AC, LeWorldModel, MDN-RNN)** | TD-MPC (L2 EMA consistency + reward/value), V-JEPA 2-AC (frozen encoder + L1 teacher-forcing and 2-step rollout), and LeWorldModel (joint MSE + SIGReg) predict deterministic point futures, whereas MDN-RNN and RSSM predict distributions over multiple possible futures. |
| **Discrete-Token World Models (VQ-VAE, IRIS, Photon-1)** | Models that quantize frames (IRIS via VQ codebook) or frame differences (Photon-1 via differential FSQ, 960 tokens/frame) into discrete tokens and predict categorical next-token probabilities across H frames x K serial codes (HK steps). |
| **Dreamer 4 Block-Causal Shortcut Forcing** | A Transformer world model using a causal video tokenizer and block-causal dynamics trained with shortcut forcing to denoise future representations in fewer generation steps. |

### Evidence Boundaries

- **Boundaries:** The lecture notes that raw latent MSE cannot be compared across different encoders, that adding sampling noise does not fix model bias, and that a richer output distribution cannot recover information discarded by the observation encoder.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3–10: Observation code vs. predictive state; VQGAN adversarial decoder; continuous patch tokens vs. VQ-VAE nearest codebook k* = argmin ||v - e_k||^2; LGSSM Kalman prediction/update recap vs. intractable nonlinear belief updates.
  - Pages 11–24: Same-frame opposite-motion ambiguity; explicit model state vs. history-conditioned prediction; teacher forcing vs. autoregressive rollout; categorical, Gaussian (NLL -> MSE when variance fixed), and MDN mixture p(y|c) = sum pi_k N(y; mu_k, Sigma_k).
  - Pages 27–44: TD-MPC (Hansen et al., 2022) L2 EMA consistency; V-JEPA 2-AC (Assran et al., 2025) frozen encoder + L1 teacher-forcing + two-step rollout loss; LeWorldModel (Maes et al., 2026) joint MSE + SIGReg; World Models (Ha & Schmidhuber, 2018) staged VAE + MDN-RNN.
  - Pages 45–59: RSSM (Hafner et al., PlaNet 2019 / Dreamer V1–V4) posterior q_phi(u_t | h_t, e_t), prior p_theta(u_t | h_t), joint ELBO L_t = E_q[-log p_theta(o_t | h_t, u_t)] + beta D_KL(q || p); Dreamer V1 (Gaussian) -> V2/V3 (categorical + KL balancing) -> V4 (Transformer + causal tokenizer + shortcut forcing); IRIS (Micheli et al., ICLR 2023) VQ + AR Transformer; Photon-1 (Li & Li, 2026) 106B/5B active, 575M frames, 960 differential FSQ tokens/frame.
  - Pages 60–67: Model structure & learning comparison tables; compounding error calculation x_{t+1} = x_t + a_t, x_hat_{t+1} = g x_hat_t + a_t (g=1.08: step 12 one-step error 0.160 vs. rollout error 5.823); missing history vs. OOD; sequential generation cost HK; episode-level evaluation checklist.
