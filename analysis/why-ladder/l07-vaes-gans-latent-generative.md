# Generative Models I: VAEs, GANs, and Latent Image Generation

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l07-vaes-gans-latent-generative`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-07-generative-models-i.txt`
- **SHA-256:** `7b95f70536649d6b422593521f21cfe3b7102e19e1552e563e27a15787e3fb0a`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of mapping each input to a single deterministic point prediction (which averages equally likely outcomes into an impossible mean), latent-variable generative models define an observation distribution through hidden causes—either via Variational Autoencoders (VAEs) trained by amortized variational inference maximizing the ELBO (reconstruction likelihood minus prior KL, using reparameterization z = mu(x) + sigma(x) * eps to pass gradients through sampling), Conditional VAEs (CVAEs), or Generative Adversarial Networks (GANs) trained via real-versus-generated discrimination—and connect observation compression to recurrent dynamics in Ha & Schmidhuber's World Models (2018).
2. **Why it helps:** Separating an inferred latent cause from a decoder likelihood lets one simple prior distribution generate many distinct coherent observations, while reparameterization keeps encoder gradients flowing through sampled codes and the ELBO balances reconstruction fidelity against compatibility with the prior so new samples can be drawn without seeing a real image.
3. **Why that matters (`information` limit):** An observation model must control how much input information passes into its latent code while still representing genuine uncertainty across multiple plausible outcomes. The VAE prior KL explicitly decomposes into input mutual information I_q(X; Z) plus aggregate prior mismatch D_KL(q_phi(z) || p(z)): too little information causes posterior collapse (z carries no clue about x even with nonzero variance), whereas an adversarial generator without coverage checks can suffer mode collapse and omit half of the valid outcomes.
4. **Simple picture:** Imagine a sketch artist who must draw a car approaching a fork in the road where it turns left half the time and right half the time: a single average drawing puts a blurry ghost car straight into the wall, whereas a hidden-cause model first flips a coin for the driver's choice and then draws a crisp car taking that chosen lane.
5. **Disproof test:** Evaluate a trained VAE or GAN on three separate axes rather than reconstruction error alone: (1) check whether q_phi(z | x) actually changes with x and whether the decoder uses z (testing for posterior collapse where I_q(X; Z) ≈ 0), (2) draw unconditional samples from the prior p(z) and measure whether all modes of a known multi-modal dataset appear (testing for prior-aggregate mismatch or GAN mode collapse), and (3) transfer a controller trained inside a VAE + MDN-RNN dream to the real environment to test whether the policy exploits missing model information.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `average`, `choice`, `cause`, `budget`, `guess`
- **Question & purpose:** Why does predicting the single average picture fail when several outcomes are possible, and how do hidden-cause models keep both crisp detail and real choices?
- **Plain answer:** When two outcomes are equally likely, the single average guess lands right in the middle where neither real outcome exists. A hidden-cause model fixes this by picking a hidden choice first, then drawing the scene that matches that choice. To learn this from real pictures, one approach pairs a reader that infers the hidden cause with a drawer that rebuilds the picture under a tight information budget. Another approach trains a drawer against a judge that tries to spot fake pictures from real ones.
- **Answer-changing condition:** If the information budget is squeezed too tight, the reader drops all clues about the picture and outputs pure noise. If a judge-based drawer finds one safe look that fools the judge, it stops drawing the other valid choices.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A weather forecaster who knows a storm will either stay north or swing south: giving one average track right down the middle predicts rain in the one town that stays dry, whereas issuing two distinct scenario maps captures the real possibilities.
- **What the analogy does NOT preserve:** A weather map does not have to be compressed through a learned bottleneck trained on pixel errors, nor can a policy exploit a weather forecast by deliberately steering into unmodeled edge cases the way a controller trained inside an imperfect VAE + MDN-RNN world model can exploit simulator flaws.
- **Unfamiliar transfer puzzle:** A speech synthesis team trains a latent-variable audio model and notices that the latent vector has healthy unit variance across all clips, yet every reconstructed sentence sounds like the same generic monotone voice regardless of the input speaker. Why did checking latent variance fail to catch the problem?
- **Same mechanism:** In VAE posterior collapse, the conditional code q_phi(z | x) equals the standard normal prior N(0, I) for every input, so z still has full unit variance while carrying zero input information I_q(X; Z) = 0—just as Lecture 7 Slide 32 warns that posterior collapse is a loss of input information, not necessarily a constant vector.

### Transfer Rubric

- **Strong:** Identifies posterior collapse: every input maps to the same random prior distribution, so variance looks nonzero even though the code carries no speaker-specific information and the decoder ignores it; suggests measuring mutual information or checking whether reconstructed audio changes when z is resampled or swapped across speakers.
- **Partial:** Recognizes that the decoder is ignoring the input or that the bottleneck is too strong, but confuses posterior collapse with a constant zero vector or fails to explain why variance can stay nonzero.
- **Misconception:** Assumes nonzero latent variance proves the encoder is preserving speaker identity, or concludes that adding more random noise will restore the missing speaker details.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **ELBO (Evidence Lower Bound) & Amortized Variational Inference** | A tractable training score that lower-bounds data log-likelihood by subtracting the KL gap between the encoder's inferred hidden-cause distribution q_phi(z | x) and the prior p(z) from the decoder's reconstruction log-likelihood. |
| **Reparameterization Trick** | Writing a sampled hidden cause as z = mu_phi(x) + exp(l_phi(x)/2) * eps with parameter-free noise eps ~ N(0, I) so reconstruction errors can still update the encoder. |
| **Rate-Distortion Decomposition & Posterior Collapse** | Splitting average VAE KL into input information I_q(X; Z) plus aggregate prior mismatch D_KL(q_phi(z) || p(z)); posterior collapse happens when I_q(X; Z) ≈ 0 so the latent carries no clue about x even though it stays Gaussian. |
| **GAN (Generative Adversarial Network) & Mode Collapse** | A generator trained to fool a real-versus-generated discriminator without an explicit likelihood or encoder; mode collapse occurs when generated samples look convincing yet miss whole regions of valid outcomes. |
| **World Models (Ha & Schmidhuber, 2018): V-M-C & Model Exploitation** | A three-part system pairing a frame VAE (Vision), an MDN-RNN predicting mixtures over future latents (Memory), and a CMA-ES controller (Control) that can exploit flaws in the learned dream if evaluated only inside the model. |

### Evidence Boundaries

- **Boundaries:** The lecture clarifies that blurry outputs are not unavoidable in every VAE (depending on z information, likelihood family, and architecture), that evaluating reconstruction does not certify prior generation, and that a VAE alone is an observation model—not a complete world model—until paired with action-conditioned temporal dynamics and closed-loop control tests.
- **Verification script:** `none`
- **Source spans:**
  - Pages 8–10: Conditional mean g*(c) = E[Y|c] = 0 for Y in {-1, +1}; SIGReg frequency test C = (1/B) sum cos(omega u_b), S = (1/B) sum sin(omega u_b) showing distribution constraints do not identify task relevance.
  - Pages 15–28: T=0 SSM reduction p(s_0, o_0) -> p_theta(z, x) = p(z) p_theta(x|z); fixed-variance Gaussian decoder NLL = scaled MSE + C; intractable marginal likelihood; amortized variational inference; exact ELBO identity log p_theta(x) = L_ELBO(x) + D_KL(q_phi(z|x) || p_theta(z|x)); closed-form Gaussian KL; reparameterization z = mu_phi(x) + exp(l_phi(x)/2) * eps.
  - Pages 29–35: Reconstruction vs. prior generation; SIGReg vs. VAE KL decomposition E_x D_KL(q_phi(z|x) || p(z)) = I_q(X;Z) + D_KL(q_phi(z) || p(z)) with 1D example (0 vs. log 2 nats); posterior collapse; rate-distortion D + beta R; CVAE L(x,c) = E_q log p_theta(x|z,c) - D_KL(q_phi(z|x,c) || p_theta(z|c)).
  - Pages 38–40: GAN minimax objective min_G max_D E[log D(x)] + E[log(1 - D(G(z)))]; contrast with SimCLR; mode collapse 50%/50% data vs. 100%/0% generator.
  - Pages 41–51: Schmidhuber (1990); Ha & Schmidhuber (2018) World Models V (VAE) + M (MDN-RNN mixture p_psi(z_{t+1,j} | z_t, a_t, h_t)) + C (CMA-ES controller); CarRacing real-env control vs. VizDoom dream training; model exploitation; synthesis table of three collapse problems (noncontrastive, VAE posterior, GAN mode).
