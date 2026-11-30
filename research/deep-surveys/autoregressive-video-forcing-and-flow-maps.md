# Deep Survey: Autoregressive Video Forcing, Fast Flow Maps & Normalizing Flows

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt` (61 slides)
> - `raw-material/extracted/lecture-12-video-diffusion-models.txt` (61 slides)
> - `raw-material/extracted/lecture-13-video-world-models-fast-sampling.txt` (68 slides)
> - `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt` (70 slides)
> - `raw-material/extracted/special-topic-normalizing-flows-world-models.txt` (90 slides)

## 1. Twin Bottlenecks of Interactive Video World Models
Turning a bidirectional video diffusion model (U-Net / DiT with full $O(T'^2 S^2)$ or factorized $O(T' S^2 + S T'^2)$ space-time attention, Lecture 12) into a live interactive world simulator hits two coupled walls:
1. **Exposure Bias & Compounding Drift (Feedback / Delay):** Training under Teacher Forcing always feeds spotless ground-truth past frames, leaving the generator uncalibrated to its own slightly flawed rollouts at inference time.
2. **Multi-Step Sampling Latency (Waiting / Movement):** Standard DDPM/flow ODE integration requires dozens of sequential neural evaluations per chunk, violating real-time interactive frame budgets.

## 2. Stabilizing Autoregressive Video Rollouts
Lectures 13 and 14 trace the progression from Teacher Forcing to stable long-horizon interactive rollouts:
- **Diffusion Forcing:** Assigns independent per-position noise levels during training so the model learns to denoise future frames conditioned on noisy, imperfect history.
- **Self Forcing:** Trains causally with a rolling KV cache on the model's own self-generated rollout prefixes and random denoising exits, supervising sequence realism via distribution-matching distillation (DMD/DMD2 reverse KL score difference $s_\phi - s_T$, Drifting batch local mean difference, and FD-Loss).
- **Causal Forcing & Self-Forcing++:** Causal Forcing corrects hidden future-noise averaging under bidirectional paired regression; Self-Forcing++ supervises random $K$-chunk windows drawn from much longer $L \gg K$ self-rollouts so stability extends beyond the teacher clip horizon.

## 3. Fast Few-Step Sampling & Exact-Likelihood Normalizing Flows
- **Trajectory-Based Distillation (Lecture 13):** Progressive Distillation, Reflow, Flow Maps $F_{s,t}$, BOOT, $\pi$-Flow, Consistency Models, and MeanFlow / iMF ($u = v + (t-s) du/ds$ via Jacobian-vector products) collapse 50-step ODE paths into 1–4 direct jumps.
- **Normalizing Flows as World Models (Special Topic, 90 slides):** Autoregressive Transformer flows (TARFlow, STARFlow FID `2.40`, STARFlow-V VBench `78.67/79.70`, STARFlow2) restore exact continuous log-likelihood via triangular Jacobians and noise-augmented Tweedie denoising. In NFWM, inverse-dynamics geometry shaping lifts Push-T success from `34%` to `86%` and achieves `0.97` 6-step collision readout on Flappy Bird (vs. `0.05–0.07` baselines).

## 4. What Evidence Does Not Establish
Local lecture slides verify fast-sampling distillation and Self-Forcing stability over extended clips, but note that 2D KV-cached video rollouts still lose 3D object permanence once scenes rotate out of the finite context window.
