# Normalizing Flows for Exact-Likelihood World Models

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-st-normalizing-flows-world-models`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/special-topic-normalizing-flows-world-models.txt`
- **SHA-256:** `9d872a98ad94f355a236695e9ef16f70dad726b8262d300aa5b45f0909d5fd78`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Normalizing-flow world models (TARFlow, STARFlow, STARFlow-V, STARFlow2, and NFWM) replace multi-step diffusion loops and non-invertible MSE predictors with invertible autoregressive Transformer flows trained by exact continuous log-likelihood at a chosen noise resolution, paired with an inverse-dynamics head in NFWM to shape the invertible latent geometry for control.
2. **Why it helps:** Triangular Jacobians make exact log-density and its volume correction computable in one parallel pass during training, unifying discrete text probability and continuous visual density under one likelihood principle; meanwhile, invertible noise-smoothed density preserves multimodal future branches and rare failure signals (like imminent collision), and adding an inverse-dynamics loss aligns latent distances with action-induced state changes for CEM planning.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Training proxies often diverge from real decision needs: unsmoothed continuous density can cheat by spiking arbitrarily high on finite data, plain MSE predictors average distinct future branches and wash out rare collision signals during rollouts, and pure reconstruction likelihood does not define a goal distance useful for control (Push-T planning drops from 86% to 34% without inverse dynamics and 28% without NLL).
4. **Simple picture:** A careful mapmaker uses a reversible grid that never erases small landmarks like hidden cliffs, marks how much each square stretches so probabilities stay honest, and adds road-travel signs so distance on the map actually matches how hard it is to steer from here to the goal.
5. **Disproof test:** If an NFWM trained without inverse-dynamics geometry shaping matched the 86% Push-T planning rate, or if a deterministic MSE+SIGReg predictor preserved multimodal Teleport branches and the 6-step Flappy Bird collision readout (0.97 vs. 0.05-0.07) without invertible exact-density training, this explanation would be disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `reversible`, `stretch`, `blur`, `branches`, `goal`
- **Question & purpose:** Why can a reversible likelihood model keep track of branching futures and rare dangers that average-error predictors blur away, yet still need extra shaping to guide a robot?
- **Plain answer:** When one action can lead to two different outcomes, an average-error predictor splits the difference into an impossible blur. A reversible model maps each scene to simple random numbers and tracks every local stretch. That lets it score exact probabilities and sample distinct branches instead of averaging them. Keeping the map reversible also prevents small safety cues from vanishing during multi-step imagination. Still, exact scene scoring alone does not tell a planner how far a state sits from a goal. Training must also shape the map around how actions move things.
- **Answer-changing condition:** If continuous data are not smoothed to a chosen finite scale, exact scoring can cheat by building razor-thin spikes on training examples. At the same compute budget, one-by-one sampling can also lag behind parallel samplers in speed or visual polish.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of packing a fragile diorama into a labeled moving box that can be unpacked back to the exact original layout without losing a single piece. If you only take a blurry average photo of two possible room layouts, you lose both rooms and miss a small tripwire on the floor; a reversible packing list keeps every piece intact, yet you still need a floor plan showing which moves bring a chair closer to its target spot.
- **What the analogy does NOT preserve:** The analogy does not show the mathematical Jacobian log-determinant volume correction that keeps continuous densities normalized, nor does it show that STARFlow splits work into shallow reversible blocks plus a deep causal autoregressive prior so training stays parallel while sampling becomes sequential.
- **Unfamiliar transfer puzzle:** A medical ICU simulator predicts patient vital signs over the next 6 hours under a chosen drug dose. When trained with squared-error loss on compressed embeddings, it predicts smooth average curves that miss sudden rare blood-pressure crashes during 6-step rollouts, and when switched to a pure density model without action-effect supervision, planners struggle to rank doses by distance to a healthy target state. What two changes resolve these failures?
- **Same mechanism:** Both failures come from a proxy gap between the training loss and decision utility: squared error averages multimodal outcomes and drops rare crash signals over rollouts, while pure density lacks action-aligned goal geometry; an invertible noise-smoothed density model preserves distinct branches and crash cues, and adding an inverse-dynamics objective aligns latent distance with drug-action effects.

### Transfer Rubric

- **Strong:** Recommends a noise-smoothed invertible density model to capture multimodal futures and preserve rare crash cues across rollouts, plus an inverse-dynamics shaping loss so latent distance reflects reachable action progress toward the healthy goal.
- **Partial:** Identifies that squared error averages multimodal outcomes and suggests a probabilistic model, but omits either the finite noise resolution needed for continuous density or the geometry-shaping term needed for goal-distance planning.
- **Misconception:** Claims that maximizing continuous density without noise smoothing is always well-behaved on finite data, or that perfect observation recoverability automatically gives a good distance measure for planning.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Change of Variables and Triangular Jacobian Log-Determinant** | Scoring exact continuous probability by mapping data to a simple base distribution and summing the log stretch factors, which collapses to a fast sum (-sum s_j) for affine coupling and autoregressive layers. |
| **Noise-Augmented Likelihood and Tweedie Denoising** | Choosing a finite Gaussian noise scale sigma so continuous density cannot cheat with infinite spikes, then applying one score-based clean-up step after sampling. |
| **TARFlow, STARFlow, and STARFlow-V** | Causal Transformer autoregressive flows that stack alternating-order blocks (3+ blocks for universal approximation) and split into shallow reversible blocks plus a deep causal AR prior for high-resolution image and video synthesis. |
| **Normalizing Flow World Model (NFWM) + Inverse Dynamics Head** | An action-conditioned invertible latent world model that pairs exact conditional density with an inverse-dynamics head predicting action embeddings from neighboring latents so CEM goal distance works. |
| **Multimodal Branching and Rollout Signal Survival** | Empirical tests showing NFWM samples distinct branches in Teleport and keeps a 0.97 frozen death-signal readout across 6-step Flappy Bird rollouts where MSE+SIGReg drops to 0.05-0.07. |

### Evidence Boundaries

- **Boundaries:** The talk presents published results for TARFlow (ICML 2025), STARFlow (NeurIPS 2025), STARFlow-V (CVPR 2026), and STARFlow2 (NeurIPS 2026) alongside explicitly labeled ongoing work for NFWM and NF-CoT; it candidly flags remaining gaps in STARFlow-V video quality vs. non-causal diffusion (78.67 vs. 83.69 VBench), Teleport sample fidelity (22/50), and open scaling/latency/calibration questions (pp. 56, 74, 83-84).
- **Verification script:** `none`
- **Source spans:**
  - Pages 24-27: Contrasting diffusion's separate text/denoising losses and two inference loops with a single continuous-plus-discrete likelihood principle via change of variables.
  - Pages 28-43: Step-by-step derivation of Real NVP affine coupling layers, block-lower-triangular Jacobian, log-determinant -sum s_j(x_A), and autoregressive flows (MAF / TARFlow) where training is parallel and sampling is sequential.
  - Pages 44-48: Why unsmoothed continuous density can inflate infinitely narrow peaks on finite data, Gaussian noise smoothing at resolution sigma with Tweedie posterior-mean denoising (TARFlow, ICML 2025), and STARFlow Proposition 1 (3+ alternating-order blocks give universal approximation).
  - Pages 49-62: STARFlow deep-shallow reversible continuous tokenizer (ImageNet 256^2 FID 2.40 at 1.4B), STARFlow-V local shallow flows + global AR prior (VBench 78.67 / 79.70 vs. Wan2.1 83.69 and CogVideoX 80.91; compute-optimal scaling N_opt proportional to C^{0.64-0.65}), and STARFlow2 interleaved text-and-visual density.
  - Pages 64-79: NFWM closed-loop CEM control, inverse-dynamics geometry shaping lifting Push-T planning to 86% vs. 34% without inverse dynamics and 28% without NLL (p. 71), Teleport multimodal branching (22/50 valid branch fidelity, pp. 73-74), LIBERO Top-1 action ranking 36.0% vs. 26.04% random (p. 75), Atari Boxing return 77.37 +- 9.28 (p. 76), and Flappy Bird 6-step death-signal readout 0.97 (10/10 past first pipe) vs. 0.05-0.07 for MSE+SIGReg (p. 79).
  - Pages 83-87: Open questions on scaling, autoregressive latency vs. flow-matching integration, calibration, and benchmark caveats (Video-Index retains 96% median score after frame shuffling, p. 87).
