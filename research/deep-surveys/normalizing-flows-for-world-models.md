# Why Exact Likelihood Separates Valid Multi-Branch Futures From Blurred Averages

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `raw-material/extracted/special-topic-normalizing-flows-world-models.txt` (90 slides, 2 special-topic sessions)
  - `analysis/why-ladder/st-normalizing-flows-world-models.json`

**Why do planners inside learned world models mistake impossible mode-averaged futures for real outcomes, and how does exact continuous log-likelihood block those hallucinations?**

## 1. Why Exact Likelihood Matters for World Models
Diffusion and flow-matching models produce crisp visual samples, but they cannot cheaply compute the exact continuous log-likelihood $\log p_\theta(x_{t+1} \mid h_t, a_t)$ of an arbitrary candidate state in a single pass. When a planner searches inside a learned world model, lacking exact likelihoods makes it hard to tell whether a predicted outcome is genuinely probable or an out-of-distribution hallucination, or to score distinct multi-branch futures cleanly. In `lab07_normalizing_flow_ood_likelihood`, exact log-likelihood separates valid multi-branch outcomes (`-0.562`) from impossible blurred mean states (`-16.196`) and out-of-distribution teleports (`-65.868`), preserving a `15.633` log-likelihood margin against mode-averaged middles.

## 2. Scalable Step-by-Step Invertible Flows (TARFlow, STARFlow, STARFlow-V)
The 90-slide CIS 6280 Special Topic traces how normalizing flows closed the quality gap against diffusion models:
- **Exact Change of Variables and Triangular Jacobians:** Stacking invertible affine coupling or step-by-step blocks (Real NVP, MAF, TARFlow) makes the Jacobian determinant trivial to compute (the product of diagonal entries), giving exact continuous log-likelihoods and exact bidirectional mapping between data and Gaussian base noise.
- **Noise-Augmented Likelihood and Tweedie Denoising:** Training continuous flows directly on low-dimensional image manifolds is unstable; adding calibrated noise during likelihood training and applying a Tweedie denoising step at output stabilizes training without sacrificing exactness.
- **Empirical Milestones:** **STARFlow** (3+ alternating step-by-step attention blocks) reaches **FID `2.40`** on image generation; **STARFlow-V** scales to video generation at **VBench `78.67 / 79.70`** with compute-optimal scaling; **STARFlow2** further refines scalable invertible architectures.

## 3. Normalizing Flow World Models (NFWM) and Geometry Shaping
Applying normalizing flows directly to action-conditioned control exposes a key geometric insight:
- Plain likelihood matching does not automatically align latent directions with controllable physical actions.
- Adding **inverse-dynamics geometry shaping** in **NFWM** lifts **Push-T planning success from `34%` to `86%`**.
- On multi-branch tasks (*Teleport* and *Flappy Bird*), NFWM preserves sharp multi-branch densities without mode averaging, achieving a **6-step Flappy Bird collision readout of `0.97`** compared to `0.05–0.07` for baseline world models.

## 4. What Evidence Does Not Establish
The 90-slide special topic establishes competitive visual quality (FID `2.40`, VBench `78.67/79.70`) and strong planning/readout gains on Push-T and Flappy Bird, while noting that invertible-block compute overhead and large-scale 3D/4D physical-robot deployment remain early compared to latent diffusion DiTs.
