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

- **Familiar situation:** A coach judging players' scouting notes without seeing the game tape: to prevent players from copying a single blank template so all notes match, the coach insists that notes across different games must cover a wide, balanced spread of distinct descriptions.
- **What the analogy does NOT preserve:** A human coach can read whether the spread of notes actually describes plays on the field, whereas a statistical spread check like SIGReg only sees the shape of numbers across a batch—it cannot tell whether that spread encodes object position or meaningless background noise without a separate task test.
- **Unfamiliar transfer puzzle:** A quality team checks whether 200 factory sensors are giving diverse readings by verifying only that the average spread (variance) across sensors equals 1 and that pairs of sensor channels are uncorrelated. Why could 98% of the sensors still be stuck outputting zero without triggering an alarm?
- **Same mechanism:** Just as in Lecture 6's VCReg counterexample (196 embeddings at (0, 0) and 4 outliers at (±a, 0), (0, ±a) yielding unit sample covariance I_2 and zero VCReg penalty), four extreme outlier sensors can supply the entire required variance while 196 sensors are completely collapsed; checking projected distribution shape across random directions (SIGReg) detects that concentration.

### Transfer Rubric

- **Strong:** Explains that second-order variance and correlation constraints can be satisfied by a tiny handful of extreme outliers while 196 sensors sit stuck at zero, and proposes checking the full distribution shape (such as projecting onto multiple directions and testing for concentration against a smooth reference).
- **Partial:** Recognizes that outliers can distort variance, but does not explain how zero covariance can also hold simultaneously or how a distribution-shape check catches the pile-up.
- **Misconception:** Assumes that unit variance and zero correlation guarantee every sensor is smoothly spread out and informative.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **JEPA (Joint-Embedding Predictive Architecture: I-JEPA, V-JEPA, LeJEPA)** | A framework that encodes two related observations (or visible context and hidden target blocks) and predicts the target's learned summary in feature space rather than decoding raw pixels. |
| **Self-Distillation with EMA Teacher, Stop-Gradient, Centering, and Sharpening (DINO, BYOL, data2vec)** | Preventing trivial agreement by updating a teacher slowly from student weights (theta_T <- m theta_T + (1-m) theta_S), blocking gradients through the teacher, subtracting a running mean bias (centering), and lowering teacher temperature (sharpening). |
| **VICReg / VCReg (Variance-Invariance-Covariance Regularization)** | An explicit batch penalty enforcing a variance floor per coordinate and zero off-diagonal covariance across coordinates, which scales as O(B d^2) and can still be fooled by outlier-driven concentration. |
| **SIGReg (Sketched Isotropic Gaussian Regularization)** | Projecting a batch of B embeddings onto K random unit directions (U = Z A) and penalizing each 1D column's mismatch to a standard Gaussian, catching shape concentration in O(B M K) cost without forming an M x M covariance matrix. |
| **Masked Completion vs. Causal Forecasting (V-JEPA vs. LeWorldModel)** | Masked video completion can peek at visible frames before and after a hole, whereas causal forecasting (like LeWorldModel: z_hat_{t+1} = p_phi(z_{<=t}, a_{<=t}) with SIGReg) predicts future features strictly from past observations and actions. |

### Evidence Boundaries

- **Boundaries:** The lecture emphasizes that no single collapse-control ingredient is a universal guarantee, that avoiding collapse does not establish task-relevant information (which must be tested by downstream probes), and that masked video completion is not automatically a causal action-conditioned forecaster.
- **Verification script:** `none`
- **Source spans:**
  - Pages 7–9: Pixel MSE vs. task relevance (9,000 background pixels = 90x weight over 100 contact pixels); conditional mean blurring under squared error x_hat*(c) = E[x|c] vs. DiffMAE (2023).
  - Pages 23–26: Positive-only collapse f(v) = c => L_+ = 0; LeCun (2022) JEPA blueprint s_tilde_y = Pred(s_x, z) with latent z for forks/alternatives.
  - Pages 27–40: DINO (Caron et al., 2021) K-slot output vocabulary, cross-entropy gradient (p_k - q_k)/tau_S, one-hot vs. uniform collapse, centering c <- m_c c + (1-m_c) mean(t_b), sharpening tau_T, EMA teacher theta_T <- m theta_T + (1-m) theta_S; BYOL (Grill et al., 2020) asymmetric predictor.
  - Pages 41–50: data2vec (2022), I-JEPA (Assran et al., 2023) visible context C -> predictor g_phi(h_C, pos(T)) vs. stopped EMA teacher targets Norm([f_{theta_bar}(x)]_T), motion-direction clip ambiguity, V-JEPA (2024) L1 loss, masked completion vs. causal forecasting, V-JEPA 2.1 (2026) ViT-L ablation (SSv2 72.8 -> 72.1, ADE20K mIoU 22.2 -> 38.6).
  - Pages 52–66: VICReg / VCReg (Bardes et al., 2022) R_V and R_C formulas; 200-image outlier counterexample (196 at origin, 4 at ±sqrt(199/2) giving Cov(Z)=I_2 and R_V=R_C=0); SIGReg / LeJEPA (Balestriero & LeCun, 2025) U = Z @ A, L = (1-lambda)L_match + lambda R_SIGReg, distributed sum sharing, dense video clip cost O(BM^2) (~2.6 TB for M=802,816) vs. O(BMK).
  - Pages 69–72: JEPA variants table (I-JEPA, V-JEPA, LeJEPA, VL-JEPA, LLM-JEPA), DiffMAE/D-JEPA/VarJEPA, LeWorldModel (2026) causal preview L = L_future_feature + lambda R_SIGReg, V-JEPA 2 robot demonstration evidence chain.
