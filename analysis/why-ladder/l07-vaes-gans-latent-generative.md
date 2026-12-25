---
id: "course_concept:cis6280-l07-vaes-gans-latent-generative"
title: "Generative Models I: VAEs, GANs, and Latent Image Generation"
source: "raw-material/extracted/lecture-07-generative-models-i.txt"
sha256: "7b95f70536649d6b422593521f21cfe3b7102e19e1552e563e27a15787e3fb0a"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Generative Models I: VAEs, GANs, and Latent Image Generation

When two physical outcomes are equally likely, predicting one single average picture fails badly. The average lands right in the middle where neither real outcome exists. Latent-variable generative models fix this by sampling a hidden cause first, then drawing one crisp scene. Balancing detail against a clean sampling prior exposes a strict information limit.

## Why Does a Deterministic Point Predictor Fail on Multi-Outcome Scenes?

Take a simple outcome `Y` that equals `-1` half the time and `+1` half the time. Under squared error, the optimal single guess is the average `0`.

That mean lands right in the middle, where real data never occurs. On camera frames, one deterministic guess blends two sharp futures into a ghosted blur.

A latent-variable model avoids averaging by introducing a hidden cause `z`. First, it draws `z` from a simple prior `p(z)`. Next, a decoder generates one coherent scene conditioned on `z`. Mathematically, this static model is a State-Space Model at time `T = 0`.

## Why Do Variational Autoencoders Maximize the ELBO Using Reparameterization?

Exact maximum likelihood needs the total probability of image `x` summed over every possible hidden cause `z`. For deep neural decoders, that integral is intractable.

Variational Autoencoders (VAEs) solve this with amortized variational inference. A learned encoder predicts a distribution over hidden causes for each input `x`. Exact probability algebra splits log-likelihood into two parts:

`log p_theta(x) = L_ELBO(x) + D_KL(q_phi(z | x) || p_theta(z | x))`

Because KL divergence is never negative, `L_ELBO(x)` is a tractable lower bound called the Evidence Lower Bound. It balances two competing forces:

- Reconstruction likelihood rewards the decoder for rebuilding `x` from `z`. For a fixed-variance Gaussian decoder, this reduces to scaled MSE.
- The prior KL penalty pulls the encoder's code distribution toward the sampling prior `p(z)`.

Conditional VAEs (CVAEs) extend this by feeding extra context `c` to both encoder and decoder. Sampling `z` directly from the encoder would block gradients. The reparameterization trick fixes this cleanly:

`z = mu_phi(x) + exp(l_phi(x) / 2) * eps`

Here `eps` is parameter-free standard normal noise. Gradients now flow smoothly into the encoder's mean and scale outputs.

## Why Can a VAE Suffer Posterior Collapse While Keeping Unit Variance?

Here we hit the root information limit. Averaging the VAE prior KL across all inputs splits into two exact pieces:

`E_x[D_KL(q_phi(z | x) || p(z))] = I_q(X; Z) + D_KL(q_phi(z) || p(z))`

The first piece `I_q(X; Z)` is mutual information. It measures how much clue `z` carries about input `x`. The second piece measures aggregate mismatch against the prior `p(z)`. Under rate-distortion `D + beta R`, raising `beta` too high squeezes `I_q(X; Z)` down to zero.

This failure is called posterior collapse. Every input maps straight to the prior `N(0, I)`. Notice the trap: `z` still shows full unit variance across the batch. Yet it carries zero clue about `x`, and the decoder ignores it. Lecture 7 shows this in 1D with `0` versus `log 2` nats of input information.

## Why Do GANs Produce Sharp Samples Yet Risk Mode Collapse?

Generative Adversarial Networks (GANs) skip explicit likelihoods and encoders. A generator turns random noise into fake images. A discriminator tries to separate real images from fake ones.

Training solves a two-player minimax game:

`min_G max_D E[log D(x)] + E[log(1 - D(G(z)))]`

Because the generator is judged on realism rather than squared error, samples stay crisp. Without an explicit likelihood forcing coverage, however, a GAN can suffer mode collapse. Suppose real data splits 50 percent mode A and 50 percent mode B. A collapsed generator can output 100 percent mode A and 0 percent mode B.

Three distinct collapse failures now stand side by side:

- Noncontrastive collapse: every input maps to one constant vector with zero variance.
- VAE posterior collapse: every input maps to the random prior with unit variance but zero input information.
- GAN mode collapse: generated samples stay sharp yet drop entire valid outcome branches.

## Why Can a Controller Trained Inside a VAE World Model Exploit Its Dreams?

A frame VAE alone only models single images. It lacks temporal action dynamics. Ha and Schmidhuber's World Models (2018) paired three parts:

- Vision (`V`): a frame VAE that compresses camera pixels into `z_t`.
- Memory (`M`): an MDN-RNN that predicts mixture distributions over future codes `z_{t+1}`.
- Control (`C`): a compact CMA-ES controller that chooses actions.

In CarRacing, the controller runs in the real environment. In VizDoom, the controller trains entirely inside the VAE plus MDN-RNN dream. That exposes model exploitation. If the dream misses rare failures or physics rules, the controller finds loopholes that win inside the dream yet fail in reality.

## A Concrete Worked Example

Suppose a speech team trains a VAE on audio clips from many speakers. After training, latent vector `z` shows healthy unit variance across all clips. Yet every reconstructed sentence sounds like one generic monotone voice.

Variance alone hid posterior collapse. The KL weight squeezed the information budget too tight. The encoder mapped every speaker to `N(0, I)`. Variance stayed at `1` while mutual information `I_q(X; Z)` dropped to `0`. Swapping `z` across speakers produces zero audio change, proving the decoder ignores the code.

## What Would Prove This Explanation Wrong?

Test a trained VAE or GAN on three separate axes rather than reconstruction error alone. First, swap `z` across inputs and measure `I_q(X; Z)`. If mutual information is zero while reconstructions still track inputs, the code is bypassed.

Second, sample unconditionally from `p(z)` on a 50/50 two-mode dataset. If a generator with no coverage check always recovers both modes, mode collapse is absent. Third, move a dream-trained controller to reality. If dream score always matches real score, model exploitation does not occur.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-07-generative-models-i.txt` (pages 8–51, complete read).
- Key sections: conditional mean blur (pages 8–10), T=0 SSM, ELBO, and reparameterization (pages 15–28), KL decomposition and posterior collapse (pages 29–35), GAN mode collapse (pages 38–40), and V-M-C world models (pages 41–51).
- Boundary: blurry outputs are not unavoidable in every VAE, good reconstruction does not prove clean prior sampling, and a static VAE needs temporal dynamics to form a world model.
