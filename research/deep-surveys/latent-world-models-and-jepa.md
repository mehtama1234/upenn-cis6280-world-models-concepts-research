# Why Pixel Reconstruction Wastes Model Capacity on Distractors and How Latent Prediction Preserves Control

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `raw-material/extracted/lecture-06-representation-learning-ii.txt` (73 slides)
  - `raw-material/extracted/lecture-08-latent-world-models.txt` (67 slides)
  - `raw-material/extracted/lecture-09-planning-control-world-models.txt` (58 slides)
  - `raw-material/extracted/lecture-10-policy-value-world-models.txt` (72 slides)
  - `raw-material/resources/fetched/v-jepa-2-meta-ai.txt`, `dino-wm-world-models-on-pre-trained-visual-features-zhou-et-.txt`, `dreamerv3-hafner-et-al.txt`

**Why does a world model trained to predict every pixel spend most of its capacity on irrelevant background flicker instead of the small contact boundaries that govern control?**

## 1. The Core Problem: Pixel Variance vs. Controllable Dynamics
In visual control tasks such as PushT manipulation (Lecture 6), raw pixel squared error weights large high-variance background regions up to **90x** more heavily than small contact boundaries between the pusher and the T-block. A capacity-limited generative model trained strictly on pixel reconstruction therefore spends most of its representation budget memorizing lighting, shadows, and texture flicker rather than controllable contact geometry. In `lab01_latent_jepa`, with `18.61x` distractor variance, pixel reconstruction captures `0/2` controllable dimensions (`MSE = 1.0`), while action-conditioned latent prediction captures `2/2` controllable dimensions (`MSE = 0.0001`).

## 2. Joint-Embedding Predictive Architectures (JEPA) and Anti-Collapse Guards
Lecture 6 formalizes Yann LeCun's JEPA design alongside DINO, BYOL, I-JEPA, V-JEPA, V-JEPA 2.1, and LeWorldModel:
- Instead of decoding predicted futures back to pixel space, an encoder maps context and target observations into a compact representation space and predicts the target embedding directly.
- Because predicting in representation space admits a trivial constant-output collapse solution, non-contrastive latent predictors rely on structural anti-collapse mechanisms: exponential-moving-average target teachers with centering/sharpening (DINO), variance-covariance regularization (VICReg), or 1D Gaussian projection regularization (SIGReg / LeJEPA, scaling as $O(BMK)$ vs. $O(BM^2)$).
- Action-conditioned latent models (V-JEPA 2-AC, DINO-WM, LeWorldModel) condition the latent predictor on robot actions so planning searches directly inside the compact representation space.

## 3. Recurrent State-Space Models (RSSM) and Imagined Rollouts
Lectures 8–10 trace how latent world models handle partial observability and multi-step planning:
- **RSSM (PlaNet / Dreamer V1–V4):** Splits latent state into a deterministic recurrent memory $h_t$ and a random latent state $u_t$, pairing an observation-grounded posterior with an observation-free prior for imagined rollouts.
- **Compounding Rollout Error:** Lecture 8 quantifies step-by-step drift under an error gain $g = 1.08$: by step 12, one-step error stays `0.160` while open-loop rollout error climbs to `5.823`.
- **Planning vs. Imagined Policy Learning:** Online MPC/CEM/MPPI (Lecture 9) pays an $I \times N \times M \times H$ rollout compute cost at every tick (LeWM uses $N=300, N_e=30, H=5$ across 30 CEM rounds). Dreamer (Lecture 10) amortizes planning by training actor and critic networks inside imagined latent rollouts using pathwise dynamics gradients and finite-horizon tail-value bootstrapping $V_\psi(x_H)$ to avoid greedy short-horizon traps ($H=2, \gamma=0.9$: Plan A `(5,0)` tail `0` scores `5.0`, whereas Plan B `(0,0)` tail `10` scores `8.1`).

## 4. What Evidence Does Not Establish
Local lecture texts establish latent-vs-pixel proxy savings and anti-collapse mechanics on benchmarks such as PushT, Reacher, and Minecraft/Atari suites (DreamerV3), but do not establish that latent predictors alone suffice when human operators require photorealistic visual audits or when tiny unmodeled contact edges are discarded by the encoder.
