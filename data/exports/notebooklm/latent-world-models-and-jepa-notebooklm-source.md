# upenn-cis6280-world-models-concepts-research — Why Predicting Scene Summaries Beats Predicting Every Pixel

# Deep Survey: Latent World Models, JEPA & Imagined Policy Learning

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-06-representation-learning-ii.txt` (73 slides)
> - `raw-material/extracted/lecture-08-latent-world-models.txt` (67 slides)
> - `raw-material/extracted/lecture-09-planning-control-world-models.txt` (58 slides)
> - `raw-material/extracted/lecture-10-policy-value-world-models.txt` (72 slides)
> - `raw-material/resources/fetched/v-jepa-2-meta-ai.txt`, `dino-wm-world-models-on-pre-trained-visual-features-zhou-et-.txt`, `dreamerv3-hafner-et-al.txt`

## 1. The Core Problem: Pixel Variance vs. Controllable Dynamics
In visual control tasks such as PushT manipulation (Lecture 6), raw pixel squared error weights large high-variance background regions up to **90x** more heavily than small contact boundaries between the pusher and the T-block. A capacity-limited generative model trained strictly on pixel reconstruction therefore spends most of its representation budget memorizing lighting, shadows, and texture flicker rather than controllable contact geometry.

## 2. Joint-Embedding Predictive Architectures (JEPA) & Anti-Collapse Guards
Lecture 6 formalizes Yann LeCun's JEPA blueprint alongside DINO, BYOL, I-JEPA, V-JEPA, V-JEPA 2.1, and LeWorldModel:
- Instead of decoding predicted futures back to pixel space, an encoder maps context and target observations into a compact representation space and predicts the target embedding directly.
- Because predicting in representation space admits a trivial constant-output collapse solution, non-contrastive latent predictors rely on structural anti-collapse mechanisms: EMA target teachers with centering/sharpening (DINO), variance-covariance regularization (VICReg), or 1D Gaussian projection regularization (SIGReg / LeJEPA, scaling as $O(BMK)$ vs. $O(BM^2)$).
- Action-conditioned latent models (V-JEPA 2-AC, DINO-WM, LeWorldModel) condition the latent predictor on robot actions so planning searches directly inside the compact representation space.

## 3. Recurrent State-Space Models (RSSM) & Imagined Rollouts
Lectures 8–10 trace how latent world models handle partial observability and multi-step planning:
- **RSSM (PlaNet / Dreamer V1–V4):** Splits latent state into a deterministic recurrent memory $h_t$ and a stochastic state $u_t$, pairing an observation-grounded posterior with an observation-free prior for imagined rollouts.
- **Compounding Rollout Error:** Lecture 8 quantifies autoregressive drift under an error gain $g = 1.08$: by step 12, one-step error stays `0.160` while open-loop rollout error climbs to `5.823`.
- **Planning vs. Imagined Policy Learning:** Online MPC/CEM/MPPI (Lecture 9) pays an $I \times N \times M \times H$ rollout compute cost at every tick (e.g., LeWM uses $N=300, N_e=30, H=5$ across 30 CEM rounds). Dreamer (Lecture 10) amortizes planning by training actor and critic networks inside imagined latent rollouts using pathwise dynamics gradients and finite-horizon tail-value bootstrapping $V_\psi(x_H)$ to avoid greedy short-horizon traps (e.g., $H=2, \gamma=0.9$: Plan A `(5,0)` tail `0` scores `5.0`, whereas Plan B `(0,0)` tail `10` scores `8.1`).

## 4. What Evidence Does Not Establish
Local lecture texts establish latent-vs-pixel proxy savings and anti-collapse mechanics on benchmarks such as PushT, Reacher, and Minecraft/Atari suites (DreamerV3), but do not establish that latent predictors alone suffice when human operators require photorealistic visual audits or when tiny unmodeled contact edges are discarded by the encoder.

---

# Why Predicting Scene Summaries Beats Predicting Every Pixel

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** summary, noise, focus, blank, move

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does trying to predict every dot of a video often make a robot worse at planning its next move?

A camera view is full of shifting noise like shadows and background flicker that your move cannot control. Predicting every dot wastes model focus on that noise instead of the small object you touch. Predicting a compact scene summary keeps focus on controllable motion while extra balance rules block a lazy blank summary shortcut. This advantage flips if the summary accidentally throws away a tiny contact edge needed for the task.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Instead of decoding predicted future frames back into raw pixels, joint-embedding predictive world models (JEPA, V-JEPA 2-AC, DINO-WM, LeWorldModel) and RSSM/Dreamer architectures predict compact latent states directly, guarded by EMA teachers or variance-covariance/SIGReg anti-collapse penalties.
2. **Why it helps:** In visual manipulation tasks like PushT, raw pixel MSE weights high-variance background clutter up to 90x more than small contact regions; predicting in latent space drops uncontrollable pixel variance and lets planning or imagined actor-critic training focus on controllable dynamics.
3. **Why that matters:** Raw pixel reconstruction is a misaligned proxy for control (incentive_or_proxy_gap): finite model capacity spent predicting shifting shadows starves the exact contact states that determine task success.
4. **Simple picture:** Picture a coach planning a soccer play with colored magnets on a whiteboard instead of painting every blade of grass and fan in the stadium: keeping only player positions lets the team test ten plays in one minute.
5. **What would disprove it:** If adding high-variance random background flicker degrades an action-conditioned JEPA planner just as sharply as an equal-capacity pixel-reconstruction planner, then latent prediction is not filtering out uncontrollable pixel variance.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Using a clean subway diagram rather than a satellite photo to plan a cross-town commute.
- **Where the analogy breaks:** A human designer hand-picks which stations belong on a subway map, whereas a learned latent predictor must discover useful features automatically while actively preventing constant-output collapse and planner exploitation.
- **Boundary / counterexample:** Latent predictors cannot render human-auditable video without a separate decoder and can fail if the encoder discards subtle task-critical geometry or if an optimizer exploits uncalibrated latent hallucinations.
- **Transfer puzzle:** A warehouse camera watches a robotic arm sort small bolts under flickering skylights and moving forklift shadows. Team A trains a full-video pixel predictor; Team B trains an action-conditioned latent predictor with anti-collapse guards. *Which team handles skylight flicker without starving bolt-contact accuracy, and what new failure mode must Team B monitor?*
  - *Strong answer:* Selects Team B because pixel MSE wastes capacity on uncontrollable skylight flicker (proxy gap), while warning that Team B must guard against representation collapse and verify tiny bolt edges are preserved.
  - *Common misconception:* Claims Team A is always safer because predicting every pixel preserves all visual detail.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Joint-Embedding Predictive Architecture (JEPA)** (Predicting compact scene summaries directly instead of decoding raw pixels), **Recurrent State-Space Model (RSSM)** (Combining deterministic memory with an uncertainty summary for imagined rollouts), **SIGReg / VICReg Anti-Collapse** (Balance rules that stop the encoder from collapsing every scene into one blank constant)
- **Source:** `research/deep-surveys/latent-world-models-and-jepa.md` (SHA-256: `0cf4522c699b9f69…`)
- **What proof does not establish:** Grounded in CIS 6280 Lectures 6, 8, 9, and 10; does not establish that latent-only predictors eliminate the need for 3D geometry or visual rendering in safety-audited human-in-the-loop deployments.
