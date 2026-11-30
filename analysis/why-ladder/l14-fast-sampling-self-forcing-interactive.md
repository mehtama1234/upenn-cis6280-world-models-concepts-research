# Fast Sampling, Self Forcing, and Interactive Video World Models

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l14-fast-sampling-self-forcing-interactive`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt`
- **SHA-256:** `407680066918a7ae8f43e454e2d3ac2ad4d1378d133498d0a3e877f120cbd482`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Distribution-matching methods (DMD/DMD2, Drifting Models, and FD-Loss) replace rigid noise-to-image pairing with population-level supervision, and Self Forcing, Causal Forcing, and Self-Forcing++ apply this to causal autoregressive video by rolling out the student's own chunks during training, separating causal paired initialization from bidirectional population supervision, and supervising randomly sampled short windows across long rolling-cache rollouts.
2. **Why it helps:** Comparing generated and target populations via score differences (s_phi - s_T), kernel local mean differences (mu_p - mu_q), or feature moments frees the fast student from copying an incompatible noise-to-output pairing; initializing from a causal teacher removes hidden future-noise averaging (E[T_k(u, h) | u]), and rolling out self-generated chunks with random-window supervision exposes the student to its own late degraded contexts within a fixed memory budget.
3. **Why that matters (`information` limit):** A causal online student cannot access future noise z_{>k} that a bidirectional teacher uses when producing a paired target, creating an irreducible information barrier under paired squared-error regression; meanwhile, a short-video teacher and finite rolling KV cache limit what long-range information is directly supervised.
4. **Simple picture:** An improv actor cannot copy a movie actor's exact line-by-line delivery when the movie actor already read the final page of the script; instead, the improv actor practices live scenes using only what happened so far, while a coach judges whether each short scene looks believable as a whole.
5. **Disproof test:** If paired squared-error distillation from a bidirectional video teacher onto a causal student matched or beat causal-teacher initialization on sharpness, or if a student trained only on short 5-second clips showed zero degradation when rolled out for 60 seconds with a rolling KV cache, this explanation would be disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `crowd`, `peek`, `guess`, `window`, `memory`
- **Question & purpose:** Why does forcing a live video predictor to copy a whole-clip teacher frame by frame make its guesses blurry, and how can it learn to run far longer than the teacher?
- **Plain answer:** A teacher that builds a whole movie at once can peek ahead at later random draws before settling on an early scene. A live predictor cannot peek ahead. Forcing it to copy one exact teacher frame makes it output a blurry average guess. Crowd matching fixes this problem. The live model only needs its full rollouts to look like real clips as a group, without copying exact pairings. During practice it feeds on its own past frames through a sliding memory. The short teacher then checks one random short window at a time along much longer runs.
- **Answer-changing condition:** If the teacher itself never peeks ahead, paired copying stops averaging over hidden futures. Still, if an object stays hidden longer than the checked window and sliding memory, short-window coaching alone will not keep it consistent.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Imagine coaching a live radio play-by-play announcer using recordings of a studio narrator who watched the entire game before speaking. If you grade the live announcer on matching the narrator's exact phrasing word for word, the live announcer hedges and sounds vague because they do not know who scores next; instead, you first train them on a live-only mentor, then judge whether random five-minute clips from their full broadcast sound like real broadcasts.
- **What the analogy does NOT preserve:** The analogy hides the exact score-difference identity behind DMD and Gaussian Drifting (where subtracting the student's own score prevents collapse onto a single high-density mode), as well as the memory trick in Self Forcing that detaches earlier cached keys and values and backpropagates through only one randomly chosen denoising exit step.
- **Unfamiliar transfer puzzle:** A real-time music accompanist model must generate audio one bar at a time, and engineers want to distill it from an offline studio model that generates 8-bar songs jointly. When they train the live model with paired L2 loss on 8-bar teacher outputs, the live audio sounds muddy, and when they play 64-bar songs the harmony collapses after bar 16. How should they restructure distillation and rollout training?
- **Same mechanism:** The offline 8-bar teacher conditions early bars on future random choices unavailable to the causal accompanist, so paired L2 regression averages hidden futures into mud; replacing direct bidirectional pairing with causal-teacher initialization plus distribution matching over self-generated 64-bar rollouts supervised on random 8-bar windows solves both the hidden-future information barrier and the short-horizon mismatch.

### Transfer Rubric

- **Strong:** Identifies the causal-vs-bidirectional information mismatch (paired L2 averages over unseen future noise), proposes causal initialization plus population-level distribution matching (e.g., DMD/Drifting) on self-generated rollouts, and uses random 8-bar window supervision with rolling context for 64-bar runs while noting long-range theme memory remains limited.
- **Partial:** Suggests training on self-generated rollouts or using an adversarial loss to reduce muddiness, but misses why paired L2 onto a bidirectional teacher is fundamentally incompatible or how a short 8-bar teacher can supervise 64-bar rollouts.
- **Misconception:** Claims that a larger causal network or more paired training data from the bidirectional teacher will eliminate the averaging blur, or that matching random 8-bar windows guarantees global 64-bar musical memory.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Distribution Matching Distillation (DMD / DMD2)** | Matching the student's generated crowd to the teacher's crowd by minimizing reverse KL via the difference between a trainable fake-score denoiser and a frozen teacher score (s_phi - s_T), without rigid input-output pairing. |
| **Drifting Models and Gaussian Score Equivalence** | Computing the crowd-matching pull directly from real and generated sample batches via local mean difference V(x) = mu_p(x) - mu_q(x), which equals a smoothed score difference h^2[grad log p_h - grad log q_h] under a Gaussian kernel. |
| **Representation Frechet Loss (FD-Loss)** | Matching the feature mean and covariance of generated images against real data inside a frozen encoder, using a queue or running moments so gradients only flow through the small current batch. |
| **Self Forcing and Rolling KV Cache** | Training an autoregressive video student on its own generated prefix with detached cached keys and values and random denoising exits, then evaluating the full rollout with a bidirectional distribution-matching signal. |
| **Causal Forcing and Self-Forcing++** | Causal Forcing avoids bidirectional hidden-future averaging by initializing from a causal AR teacher before asymmetric bidirectional DMD; Self-Forcing++ trains on long rollouts (L >> K) by re-noising and supervising random K-chunk windows. |

### Evidence Boundaries

- **Boundaries:** The lecture derives DMD, Drifting, FD-Loss, Self Forcing, Causal Forcing, and Self-Forcing++ from Yin et al. (2024), Deng et al. (2026), Turan et al. (2026), Yang et al. (2026), Huang et al. (2025), Zhu et al. (2026), and Cui et al. (2025); it explicitly cautions that matching short windows does not guarantee object persistence across long occlusions and that fast visual generation alone does not certify action-conditioned physical accuracy (pp. 68, 70).
- **Verification script:** `none`
- **Source spans:**
  - Pages 24-39: DMD reverse KL derivation over noisy populations q_{theta,tau} and p_{T,tau}, score-difference gradient E[w_tau alpha_tau (dG_theta/dtheta)^T (s_q - s_T)], alternating fake-score training, and DMD2 removing paired regression plus adding a GAN discriminator.
  - Pages 41-50: Drifting Models batch local mean difference V(x) = mu_p(x) - mu_q(x), frozen target sg[x + V(x)], feature-space drifting, and exact Gaussian-kernel proof that V(x) = h^2[grad log p_h(x) - grad log q_h(x)] matching the DMD gradient when evaluated on noisy student samples.
  - Pages 51-52: FD-Loss Gaussian Frechet distance in frozen encoder space with a stored feature queue for broad population moments.
  - Pages 55-62: Self Forcing rollout training on self-generated history, full-clip bidirectional DMD supervision, memory-budget training (no grad on early steps, random denoising exit, detached KV cache), and Rolling KV cache (noting it does not guarantee persistent geometry, p. 62).
  - Pages 63-65: Causal Forcing proof that paired squared error against a bidirectional teacher T_k(u, h) regresses E[T_k(u, h) | u] over hidden future noise h = z_{>k}, motivating causal AR teacher initialization followed by asymmetric bidirectional DMD.
  - Pages 66-70: Self-Forcing++ long self-rollouts (L >> K) supervised via re-noised random K-chunk windows W_i, plus open limits on long-occlusion persistence, credit assignment, and action evaluation (pp. 68, 70).
