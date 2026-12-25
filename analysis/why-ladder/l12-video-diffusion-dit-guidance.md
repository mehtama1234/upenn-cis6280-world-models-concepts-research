---
title: "Video Diffusion Models, Diffusion Transformers, and Guidance"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-12-video-diffusion-models.txt"
sha256: "ddfc27b6ee3ab00ab7553f9d297fe73c1440eae78ebd22d5fc83278cee9d0fa8"
inspection_scope: "complete_source_read"
---

# Video Diffusion Models, Diffusion Transformers, and Guidance

Painting one video frame alone breaks motion because later frames ignore earlier ones. Cleaning every raw pixel of every frame together overflows memory fast. Video generators stay inside this boundary by compressing space and time, switching backbones, and steering samples with guidance.

## Why Does Refining Raw Video Pixels Together Hit a Hard Memory Ceiling?

Coherent motion requires every spot in a frame to check other frames. A Diffusion Transformer (DiT) chops noisy video frames into small patches called tokens. Self-attention then compares every token against every other token across the clip.

That all-to-all check grows quadratically with token count. Suppose a clip has $T'$ time steps and $S$ spatial patches per frame. Full space-time attention costs $O(T'^2 S^2)$ on every single cleanup pass.

Running that cost on raw high-resolution pixels quickly exhausts GPU memory. Even a short clip can hold hundreds of thousands of raw pixel patches. Without shrinking tokens or factoring attention, iterative cleanup cannot fit in hardware.

## Why Do Video Models Compress Clips Before Iterative Cleanup?

Cleaning raw pixels wastes compute on fine textures during every early pass. Latent Diffusion Models (Rombach et al. 2022) shrink inputs first. Space-time autoencoders such as Wan-VAE compress height, width, and frame count into a compact latent draft.

The generator cleans that compact draft across all frames at once. A decoder then expands fine pixel details in one final pass. Factorized attention cuts cost further to $O(T' S^2 + S T'^2)$ by alternating spatial and temporal passes.

Backbone choice and generation space stay separate decisions. A DiT backbone works on compressed autoencoder drafts (LDM). It also works on frozen pretrained features (RAE, Zheng et al. 2025) or raw pixels directly (JiT, Li and He 2025).

Compression carries one clear risk. If the encoder discards small moving objects, the decoder cannot bring them back later. Every space-time compressor trades token budget against fine detail preservation.

## Why Must Video Time and Generation Time Stay Separate?

Every video generator runs two different clocks at once. Video time $t$ marks where a frame sits inside the movie clip. Generation time $j$ or $\tau$ marks how far the whole draft has moved from static to clean.

Joint bidirectional models (Ho et al. 2022; Sora 2024; Wan 2025) refine all frames together. Frame 1 reads clues from Frame 50 while both remain partly noisy. That shared view keeps lighting and shapes steady across the clip. However, it only works offline because the whole clip must finish together.

## Why Does Classifier-Free Guidance Sharpen Prompts Without a Separate Classifier?

A short text prompt fits many different valid video clips. Plain conditional sampling therefore drifts toward generic or blurry scenes. Early fixes trained a separate classifier on noisy images to steer each step. Maintaining that extra noisy-image classifier was fragile and expensive.

Classifier-Free Guidance (CFG) uses one network in two modes instead. Training randomly drops the text prompt so the network learns both conditional and blank-prompt outputs. At test time, each step runs twice: once with the prompt ($\epsilon_c$) and once blank ($\epsilon_{\text{null}}$).

The sampler pushes along their difference: $\epsilon_{\text{guided}} = \epsilon_{\text{null}} + w(\epsilon_c - \epsilon_{\text{null}})$ with weight $w > 1$. That push moves samples away from generic clips and toward prompt-matched details.

## Why Does Raising Guidance Too High Break Variety and Still Miss Physics?

Guidance trades natural variety for strict prompt match. Turning weight $w$ too high forces samples into a narrow, stiff zone. Colors oversaturate, textures look harsh, and scene diversity collapses.

Guidance also doubles network work on every cleanup step. Each step must evaluate the network once with the prompt and once blank. That extra pass adds directly to generation cost.

More deeply, CFG amplifies learned visual patterns rather than real physical laws. Page 28 of the lecture warns that CFG cannot guarantee physical dynamics. In `lab08_visual_proxy_vs_physics_eval`, choosing a glossy 2D renderer yields 31.0% closed-loop success versus 92.0% for a grounded 3D model. That visual-proxy gap costs 61.0 percentage points.

## Why Does Evaluating Video Need Four Separate Checks?

A clip can look sharp in every still frame yet fail as a world model. Page 60 splits video evaluation into four axes. Those axes are frame plausibility, temporal coherence, condition adherence, and physical dynamics.

Passing the first three checks still leaves room for physical bugs. Objects can float, vanish behind hands, or pass through solid tables. Measuring physics separately prevents visual polish from hiding broken dynamics.

## A Concrete Worked Example

Suppose a weather team wants a 24-hour radar movie conditioned on coastal wind readings. All-to-all checks across raw pixels and 24 hours overflow GPU memory. Plain conditional samples also look too varied to match sharp storm warnings.

Compressing space and time, or alternating spatial and temporal attention, brings each pass inside budget. Adding CFG with a tuned weight $w$ sharpens storm alignment to wind clues.

The team still checks two hard boundaries. Compression must keep small storm cells intact for the final decoder. Meanwhile, high $w$ must not collapse real forecast uncertainty into one overconfident track.

## Plain-Word Glossary

- **Diffusion Transformer (DiT):** A patch backbone using self-attention and `adaLN` to inject noise level and prompts.
- **Generation Space (LDM, RAE, JiT):** Choosing compressed drafts, frozen encoder features, or raw pixels for cleanup.
- **Classifier-Free Guidance (CFG):** Running one network with and without a prompt, then extrapolating along their difference.
- **Factorized Attention:** Alternating within-frame and across-frame passes to cut $O(T'^2 S^2)$ cost to $O(T' S^2 + S T'^2)$.
- **Video Time vs Generation Time:** Frame order in the movie ($t$) versus cleanup progress from static to clean ($j$ or $\tau$).

## What Would Prove This Explanation Wrong?

First, run full raw-pixel space-time attention on long high-resolution clips at the same cost as compressed or factorized attention. If costs matched, the quadratic token wall would not bind.

Second, raise CFG weight $w$ steadily on a video model. If prompt match and sample variety rose together without color saturation or physical errors, the guidance boundary would fail.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-12-video-diffusion-models.txt` (Ho et al. 2022; Rombach et al. 2022; Sora 2024; Zheng et al. 2025; Li and He 2025; Wan 2025).
- **Spans:** Pages 8–16 (DDIM, ODEs); pages 21–28 (CFG and limits); pages 29–39 (DiT, LDM, RAE, JiT); pages 44–59 (space-time attention, Wan-VAE); page 60 (evaluation axes).
- **Labs:** `lab08_visual_proxy_vs_physics_eval` in `data/exports/lab-verification-results.json`.
- **Boundaries:** Covers offline bidirectional video generation. Causal, action-conditioned online rollouts are deferred to Lecture 13 (p. 61).
