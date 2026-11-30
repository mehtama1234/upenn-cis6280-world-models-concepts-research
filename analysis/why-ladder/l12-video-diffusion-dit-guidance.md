# Video Diffusion Models, Diffusion Transformers, and Guidance

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l12-video-diffusion-dit-guidance`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-12-video-diffusion-models.txt`
- **SHA-256:** `ddfc27b6ee3ab00ab7553f9d297fe73c1440eae78ebd22d5fc83278cee9d0fa8`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Video diffusion scales image generators to full clips by separating video time from generation time, compressing pixels into space-time autoencoder latents (or pretrained representation features), replacing convolutional U-Nets with patchified Diffusion Transformers (DiT) using full or factorized space-time attention, and steering outputs toward text or reference images with Classifier-Free Guidance (CFG).
2. **Why it helps:** Compressing spatial and temporal dimensions shrinks the token count processed at every sampling step, factorized or compressed space-time attention avoids paying the full quadratic interaction cost on raw pixels, and CFG extrapolates the difference between conditional and unconditional predictions from a single dropout-trained network to push samples toward condition-aligned regions without training a separate noisy-image classifier.
3. **Why that matters (`boundary_constraint` limit):** Jointly refining all frames of a video clip hits a hard memory and compute ceiling because full space-time attention grows quadratically with total space-time tokens O(T'^2 S^2) across every sampling step, while prompt conditioning faces a hard fidelity-versus-diversity boundary when guidance is pushed too high.
4. **Simple picture:** A film studio editing a whole scene at once cannot hand-paint every pixel on every frame simultaneously, so it sketches a compact storyboard, lets every frame check the script and neighboring frames, and dials up the director's notes while watching out for stiff, unnatural colors.
5. **Disproof test:** If full raw-pixel space-time attention scaled to long high-resolution clips at the same per-step cost as compressed latent or factorized attention, or if raising the CFG scale w arbitrarily increased both prompt alignment and sample variety without color saturation or physical errors, this explanation would be disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `draft`, `clues`, `frames`, `budget`, `details`
- **Question & purpose:** How can one system paint an entire moving clip that follows a written prompt without running out of memory or losing motion across frames?
- **Plain answer:** Drawing each video picture separately breaks motion, because later frames ignore earlier ones. Refining all frames together fixes that, yet raw pixels blow past any practical compute budget when every spot checks every other spot. To stay inside the budget, the system first shrinks the clip into a compact draft, cleans the whole draft together, and expands the fine details only once at the end. Written clues steer each clean-up pass, and leaning harder on those clues sharpens prompt match at the cost of variety.
- **Answer-changing condition:** If the shrinking step throws away small moving details, the final expansion cannot restore them; and if the steering weight is turned too high, scenes look oversaturated and lose natural variety.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Imagine animating a five-second cartoon under a strict studio deadline. Instead of painting full-resolution frames from scratch over and over, animators work on small rough thumbnail strips so every frame can stay consistent with every other frame, check the script on each pass, and ink the full-size artwork once at the very end.
- **What the analogy does NOT preserve:** The analogy does not capture that CFG evaluates the same network twice per step (once with the prompt and once with a blank prompt) to extrapolate beyond ordinary conditional sampling, nor that guidance only amplifies learned statistical preferences and cannot certify real physical dynamics.
- **Unfamiliar transfer puzzle:** A weather-forecast team wants to generate a coherent 24-hour radar movie conditioned on coastal wind readings, but running full all-to-all comparisons across every pixel and hour exhausts GPU memory, and standard conditional samples look too blurry and varied to match sharp storm warnings. What two design changes address these limits, and what trade-off must they monitor?
- **Same mechanism:** Both problems hit the same space-time compute boundary and conditional ambiguity trade-off: compressing the radar sequence into a compact space-time grid (or alternating spatial and temporal passes) brings repeated refinement inside memory limits, while guidance trades forecast diversity for sharper adherence to the wind readings.

### Transfer Rubric

- **Strong:** Recommends compressing space and time (or factorizing spatial and temporal attention) to stay within the quadratic token budget, plus classifier-free guidance with a tuned scale while warning that excessive guidance collapses diversity and does not guarantee physical conservation.
- **Partial:** Suggests downsampling frames or increasing conditioning weight, but omits the decoder reconstruction bottleneck or the diversity-vs-fidelity collapse at high guidance scales.
- **Misconception:** Claims that stronger prompt or sensor guidance forces the model to obey physical laws, or that backbone choice (U-Net vs. patch network) dictates whether generation must occur in pixel or latent space.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Classifier-Free Guidance (CFG)** | Running one network both with and without the prompt clues, then extrapolating along their difference (w > 1) to trade variety for stronger prompt adherence. |
| **Diffusion Transformer (DiT)** | A backbone that chops a noisy image or video grid into patches, exchanges information across them with self-attention, and injects noise level and condition via adaptive normalization. |
| **Generation Space (LDM, RAE, JiT)** | The separate choice of whether iterative clean-up updates compressed autoencoder drafts (LDM), frozen pretrained encoder features (RAE), or raw pixels directly (JiT). |
| **Space-Time Attention Cost O(T'^2 S^2) vs. Factorized O(T' S^2 + S T'^2)** | The quadratic compute budget of comparing all patches across all frames at once versus alternating within-frame and across-frame passes. |
| **Video Time vs. Generation Time (t vs. j or tau)** | The distinction between where a frame sits in the movie clip and how far the whole draft has moved from noise to a finished scene. |

### Evidence Boundaries

- **Boundaries:** The lecture derives DDIM, CFG, DiT, LDM/RAE/JiT, and joint bidirectional video flow models (Wan 2025, Ho et al. 2022, Sora 2024); it explicitly notes that joint bidirectional video models refine an entire clip offline and leaves causal, action-conditioned online rollouts to Lecture 13 (p. 61).
- **Verification script:** `none`
- **Source spans:**
  - Pages 8-16: Non-Markovian DDIM derivation, deterministic DDIM as an Euler ODE update u_k = u_j + (s_k - s_j) epsilon_theta, and continuous ODE velocity sampling.
  - Pages 21-28: Bayes-rule conditional score, Classifier Guidance, Classifier-Free Guidance training with condition dropout, combination epsilon_guided = epsilon_null + w(epsilon_c - epsilon_null), flow-sampler CFG, and guidance limits (p. 28: does not guarantee physical dynamics).
  - Pages 29-39: U-Net vs. DiT (PatchEmbed, adaLN conditioning, Unpatchify), Latent Diffusion (Rombach et al. 2022), Representation Autoencoders (Zheng et al. 2025), and JiT pixel-space flow matching (Li and He 2025).
  - Pages 44-59: Joint video diffusion/flow objective over V = (y^(1), ..., y^(T)), video time vs. generation time table (p. 45), bidirectional temporal attention (p. 47), spatial vs. temporal attention factorization (p. 50), Wan-VAE space-time compression (p. 51), attention complexity O(T'^2 S^2) vs. O(T' S^2 + S T'^2) (p. 53), and Wan text-to-video / image-to-video pipeline (pp. 54-59).
  - Page 60: Multi-axis video evaluation (frame plausibility, temporal coherence, condition adherence, and physical dynamics).
