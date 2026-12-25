---
title: "World Models for Robotics II: VLAs and World Action Models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt"
sha256: "56511ee4961caaab5211975c1b14c9509061a70b5689a3ac502c1cddb4cc4f17"
inspection_scope: "complete_source_read"
---

# World Models for Robotics II: VLAs and World Action Models

Predicting future video helps a robot learn what its moves do during training. Yet drawing a full future movie before every live move makes the robot wait while objects shift. Modern robot designs address this waiting-and-movement limit by separating training supervision from live control.

## Why Do Vision-Language-Action Policies Still Miss Physical Consequences?

A Vision-Language-Action (VLA) policy $\pi_\theta(A \mid o_t, g_t)$ maps camera views and text goals straight into robot commands. Early VLAs (RT-2, OpenVLA 7B on 970,000 Open X-Embodiment episodes) output discrete action tokens. Newer designs ($\pi_0$, $\pi_{0.5}$, $\pi_{0.7}$, GR00T N1.5) output continuous action chunks via flow matching, subtask plans, or future-feature loss (FLARE).

Pure action imitation only trains the network to copy human commands. It never checks whether a block lifted cleanly, tipped over, or slipped out. Without visual outcome targets, policies can rely on brittle visual habits that break when contact shifts.

## Why Do World-Action Models Train on Future Video and Actions Together?

World-Action Models (WAMs) predict actions and future frames together: $p_\theta(a_{t:t+H-1}, o_{t+1:t+H} \mid o_t, g_t)$. Systems such as DreamZero, Dream-1, and LingBot-VA supervise both motor moves and camera outcomes. VERA splits the work into two stages: draw a visual plan first, then infer commands with a learned pixel-to-action Jacobian.

Joint modeling also lets robots reuse abundant action-free human and robot videos. A Unified World Model (UWM) assigns separate diffusion noise clocks to actions and video inside one network. One set of weights runs as a forward model, inverse model, policy, or action-free video predictor.

## Why Does Generating Full Video Before Every Move Hurt Live Control?

Denoising high-resolution future frames takes multiple heavy network passes. While the robot pauses to draw that movie, cloth shifts, blocks slide, and contact forces change. By the time the action arrives, the physical scene has moved on.

On Fast-WAM's towel-folding setup (slide 59), imagine-then-act video generation takes 810 ms per action chunk. In `lab04_wam_latency_sim2real`, adding 3 control ticks of 810 ms imagination delay pushes tracking cost to 2.062. A nominal VLA keeps cost at 0.1452.

## Why Does Fast-WAM Keep Video Learning in Training and Drop It Live?

Fast-WAM separates practice from live control cleanly. During training, it predicts both future video tokens and action chunks. Its shared visual backbone learns physical cause and effect from those video targets.

Structurally, however, Fast-WAM blocks the action head from reading future-video tokens. Because live actions never read denoised future frames, deployment skips video generation completely. Chunk latency drops from 810 ms down to 190 ms on towel folding.

In `lab04_wam_latency_sim2real`, that 190 ms direct WAM keeps cost at 0.0162 under a 0.45x friction shift. LingBot-VA takes a complementary path by overlapping video prediction with active motor execution.

## Why Do Compact Latent or 3D Predictors Compete With Pixel Video Models?

Offline video simulators work well for checkpoint scoring (DreamDojo) and synthetic demo creation (DreamGen). Live control faces a tighter time budget. Predicting compact feature grids (DINO-WM, V-JEPA 2-AC) or 3D point shifts (PointWorld, PointWAM) skips raw background pixels.

A planner can score candidate moves directly by feature distance to a goal image. That runs far faster than denoising full color video.

Training-time video losses are also not a guaranteed win. On the RoboTwin 2.0 ablation (slide 55), video supervision helped on familiar clean tasks. Under visual shifts, however, gains became inconsistent.

## Why Can Waiting for a Visual Plan Still Pay Off in Static Scenes?

Decision-time wait hurts most when objects slide, tip, or roll while the robot thinks. Suppose a scene stays completely still while the robot pauses. Then waiting 810 ms to check a visual plan can pay off if it avoids a costly grasp error.

## A Concrete Worked Example

Suppose a warehouse forklift team adds a high-resolution video predictor to its steering model. Offline, the video loss helps the model spot pallet tilts. On the live floor, however, the forklift brakes late and bumps racks.

Live video denoising added waiting delay while the heavy forklift kept rolling. Keeping video prediction as a training-only loss removes that live wait. Switching live lookahead to compact 3D points or visual features also cuts delay while keeping physical awareness.

## Plain-Word Glossary

- **VLA Policy (RT-2, OpenVLA, $\pi_0$, GR00T N1.5):** Mapping camera views and text goals straight to action tokens or chunks.
- **World-Action Model (WAM):** Jointly modeling actions and future camera outcomes during training or control.
- **Unified World Model (UWM):** One diffusion network with separate noise clocks for actions and video.
- **VERA:** Generating a target future video first, then inferring moves via a pixel-action Jacobian.
- **Fast-WAM:** Training with future video while blocking action tokens from reading future-video tokens (190 ms vs 810 ms).
- **Latent Feature World Models (DINO-WM, V-JEPA 2-AC):** Predicting compact visual feature grids instead of raw pixels.

## What Would Prove This Explanation Wrong?

Compare Fast-WAM (training-only video loss, 190 ms live actions) against an imagine-then-act WAM (810 ms future video) on dynamic tasks. Hold the wall-clock decision budget equal. If full live video denoising beats both Fast-WAM and compact 3D or feature planners despite the wait, this waiting-time claim is overstated.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt`.
- **Spans:** Pages 3–18 (VLA progression, OpenVLA 970,000 episodes, $\pi_0$–$\pi_{0.7}$, GR00T N1.5); pages 19–28 (WAMs, VERA); pages 29–38 (DreamZero, Dream-1, UWM); pages 39–53 (DreamDojo, DreamGen, PointWorld, DINO-WM, V-JEPA 2-AC); pages 54–63 (Fast-WAM, RoboTwin 2.0, LingBot-VA).
- **Labs:** `lab04_wam_latency_sim2real` in `data/exports/lab-verification-results.json`.
- **Boundaries:** The 190 ms vs 810 ms latencies come from Fast-WAM's towel-folding setup (slide 59). The ablation comes from RoboTwin 2.0 (slide 55). Live video generation remains an open budget trade-off.
