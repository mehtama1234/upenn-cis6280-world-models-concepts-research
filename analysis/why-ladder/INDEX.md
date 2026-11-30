# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 20
- **Review status:** `draft_awaiting_meaning_review` (20)
- **Fundamental limits:** `information` (5), `feedback_or_delay` (4), `boundary_constraint` (3), `incentive_or_proxy_gap` (3), `waiting_or_movement` (3), `sample_support` (2)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (20)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| World Models: Learning an Internal Simulator to Act and Reason | [l01-world-models-overview.md](l01-world-models-overview.md) | `feedback_or_delay` | `raw-material/extracted/lecture-01-world-models-overview.txt` | `draft_awaiting_meaning_review` |
| Probabilistic World Models: From Historical Roots to Latent Transitions | [l02-probabilistic-formulation-rollouts.md](l02-probabilistic-formulation-rollouts.md) | `information` | `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt` | `draft_awaiting_meaning_review` |
| Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap | [l03-environments-simulators-rollouts.md](l03-environments-simulators-rollouts.md) | `boundary_constraint` | `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt` | `draft_awaiting_meaning_review` |
| State-Space Models and Belief Inference: Tracking Hidden Reality from Noisy Clues | [l04-state-space-models-belief-inference.md](l04-state-space-models-belief-inference.md) | `information` | `raw-material/extracted/lecture-04-state-space-models.txt` | `draft_awaiting_meaning_review` |
| Self-Supervised Representations I: Learning Visual Structure Without Labels | [l05-self-supervised-representations-i.md](l05-self-supervised-representations-i.md) | `sample_support` | `raw-material/extracted/lecture-05-representation-learning-i.txt` | `draft_awaiting_meaning_review` |
| Self-Supervised Representations II: JEPA and Masked Latent Prediction | [l06-jepa-masked-latent-prediction.md](l06-jepa-masked-latent-prediction.md) | `incentive_or_proxy_gap` | `raw-material/extracted/lecture-06-representation-learning-ii.txt` | `draft_awaiting_meaning_review` |
| Generative Models I: VAEs, GANs, and Latent Image Generation | [l07-vaes-gans-latent-generative.md](l07-vaes-gans-latent-generative.md) | `information` | `raw-material/extracted/lecture-07-generative-models-i.txt` | `draft_awaiting_meaning_review` |
| Latent World Models: RSSM, PlaNet, and Compact Imagined Rollouts | [l08-latent-world-models-rssm.md](l08-latent-world-models-rssm.md) | `feedback_or_delay` | `raw-material/extracted/lecture-08-latent-world-models.txt` | `draft_awaiting_meaning_review` |
| Planning and Control with World Models: MPC, CEM, and MPPI | [l09-planning-control-mpc-cem-mppi.md](l09-planning-control-mpc-cem-mppi.md) | `waiting_or_movement` | `raw-material/extracted/lecture-09-planning-control-world-models.txt` | `draft_awaiting_meaning_review` |
| Policy and Value Learning in World Models: Dreamer and Actor-Critic Imagination | [l10-policy-value-learning-dreamer.md](l10-policy-value-learning-dreamer.md) | `boundary_constraint` | `raw-material/extracted/lecture-10-policy-value-world-models.txt` | `draft_awaiting_meaning_review` |
| From Dreamer Latent Rollouts to Diffusion and Flow Matching World Models | [l11-dreamer-diffusion-flow-matching.md](l11-dreamer-diffusion-flow-matching.md) | `waiting_or_movement` | `raw-material/extracted/lecture-11-dreamer-diffusion-flow-matching.txt` | `draft_awaiting_meaning_review` |
| Video Diffusion Models, Diffusion Transformers, and Guidance | [l12-video-diffusion-dit-guidance.md](l12-video-diffusion-dit-guidance.md) | `boundary_constraint` | `raw-material/extracted/lecture-12-video-diffusion-models.txt` | `draft_awaiting_meaning_review` |
| Video World Models, Diffusion Forcing, and Fast Sampling | [l13-video-world-models-diffusion-forcing.md](l13-video-world-models-diffusion-forcing.md) | `feedback_or_delay` | `raw-material/extracted/lecture-13-video-world-models-fast-sampling.txt` | `draft_awaiting_meaning_review` |
| Fast Sampling, Self Forcing, and Interactive Video World Models | [l14-fast-sampling-self-forcing-interactive.md](l14-fast-sampling-self-forcing-interactive.md) | `information` | `raw-material/extracted/lecture-14-fast-sampling-interactive-world-models.txt` | `draft_awaiting_meaning_review` |
| 3D and 4D World Representations: From Radiance Fields to Pointmaps | [l15-3d-4d-world-representations.md](l15-3d-4d-world-representations.md) | `information` | `raw-material/extracted/lecture-15-3d-4d-representations.txt` | `draft_awaiting_meaning_review` |
| Learning 3D and 4D World Models: PointWorld and 3D Flow | [l16-learning-3d-4d-pointworld.md](l16-learning-3d-4d-pointworld.md) | `sample_support` | `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt` | `draft_awaiting_meaning_review` |
| World Models for Robotics I: MPC, Sim-to-Real, and SuperMimic | [l17-robotics-mpc-supermimic-sim2real.md](l17-robotics-mpc-supermimic-sim2real.md) | `feedback_or_delay` | `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt` | `draft_awaiting_meaning_review` |
| World Models for Robotics II: VLAs and World Action Models | [l18-robotics-vla-world-action-models.md](l18-robotics-vla-world-action-models.md) | `waiting_or_movement` | `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt` | `draft_awaiting_meaning_review` |
| LLMs and Code as Executable World Models | [l19-llms-code-executable-world-models.md](l19-llms-code-executable-world-models.md) | `incentive_or_proxy_gap` | `raw-material/extracted/lecture-19-llms-as-world-models.txt` | `draft_awaiting_meaning_review` |
| Normalizing Flows for Exact-Likelihood World Models | [st-normalizing-flows-world-models.md](st-normalizing-flows-world-models.md) | `incentive_or_proxy_gap` | `raw-material/extracted/special-topic-normalizing-flows-world-models.txt` | `draft_awaiting_meaning_review` |
