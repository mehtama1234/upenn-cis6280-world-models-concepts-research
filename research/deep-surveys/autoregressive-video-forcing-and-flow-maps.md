# Why Interactive Video Simulators Drift Over Time and How Self-Forcing With Shortcut Maps Fixes Them

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt` (61 slides)
  - `raw-material/extracted/lecture-12-video-diffusion-models.txt` (61 slides)
  - `raw-material/extracted/lecture-13-video-world-models-fast-sampling.txt` (68 slides)
  - `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt` (70 slides)
  - `raw-material/extracted/special-topic-normalizing-flows-world-models.txt` (90 slides)

**Why does a video generator that looks sharp when fed real past frames fall apart when it must feed on its own predictions, and why does fixing that drift still leave it too slow for live control?**

## 1. Twin Bottlenecks of Interactive Video World Models
Turning a bidirectional video diffusion model (U-Net or DiT with full $O(T'^2 S^2)$ or factorized $O(T' S^2 + S T'^2)$ space-time attention, Lecture 12) into a live interactive world simulator hits two coupled walls:
1. **Exposure Bias and Compounding Drift (Feedback / Delay):** Training under Teacher Forcing always feeds spotless ground-truth past frames. Because the generator never practices recovering from its own small mistakes during training, errors compound rapidly during live step-by-step rollouts. In `lab02_video_self_forcing`, Teacher Forcing reaches a 50-step rollout error of `4.2374`.
2. **Multi-Step Sampling Latency (Waiting / Movement):** Standard denoising and flow integration require dozens of sequential neural evaluations per video chunk, violating real-time interactive frame budgets.

## 2. Stabilizing Step-by-Step Video Rollouts
Lectures 13 and 14 trace the progression from Teacher Forcing to stable long-horizon interactive rollouts:
- **Diffusion Forcing:** Assigns independent per-position noise levels during training so the model learns to denoise future frames conditioned on noisy, imperfect history.
- **Self Forcing:** Trains causally with a rolling key-value cache on the model's own self-generated rollout prefixes and random denoising exits. It supervises sequence realism using distribution-matching shortcut objectives (DMD/DMD2 reverse KL score difference $s_\phi - s_T$, Drifting batch local mean difference, and FD-Loss). In `lab02_video_self_forcing`, Self Forcing cuts 50-step drift from `4.2374` down to `0.3806`.
- **Causal Forcing and Self-Forcing++:** Causal Forcing corrects hidden future-noise averaging under bidirectional paired regression; Self-Forcing++ supervises random $K$-chunk windows drawn from much longer $L \gg K$ self-rollouts so stability extends beyond the teacher clip horizon.

## 3. Fast Few-Step Sampling and Exact-Likelihood Normalizing Flows
- **Trajectory-Based Shortcut Training (Lecture 13):** Progressive Shortcut Training, Reflow, Flow Maps $F_{s,t}$, BOOT, $\pi$-Flow, Consistency Models, and MeanFlow / iMF ($u = v + (t-s) du/ds$ via Jacobian-vector products) collapse 50-step integration paths into 1 to 4 direct jumps. In `lab02_video_self_forcing`, a 2-step Flow Map reaches `0.0064` error, outperforming 50-step Euler (`0.02`) in 25x fewer steps while 2-step Euler degrades to `0.5183`.
- **Normalizing Flows as World Models (Special Topic, 90 slides):** Step-by-step invertible attention flows (TARFlow, STARFlow FID `2.40`, STARFlow-V VBench `78.67/79.70`, STARFlow2) restore exact continuous log-likelihood via triangular Jacobians and noise-augmented Tweedie denoising. In NFWM, inverse-dynamics geometry shaping lifts Push-T success from `34%` to `86%` and achieves `0.97` 6-step collision readout on Flappy Bird (compared to `0.05–0.07` baselines).

## 4. What Evidence Does Not Establish
Local lecture slides verify fast-sampling shortcut training and Self-Forcing stability over extended clips, but note that 2D key-value-cached video rollouts still lose 3D object permanence once scenes rotate out of the finite context window.
