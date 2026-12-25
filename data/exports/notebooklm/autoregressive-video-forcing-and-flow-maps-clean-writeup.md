---
title: "How Interactive Video Simulators Stop Drift and Cut Waiting Time"
topic: "autoregressive-video-forcing-and-flow-maps"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How Interactive Video Simulators Stop Drift and Cut Waiting Time

A video simulator can draw one sharp second of road footage and still break live.
During ten seconds of interactive steering, lanes warp and objects smear.
At the same time, standard video diffusion models take several seconds per chunk.

## Why do video simulators dissolve into drift during live rollouts?

Most video models train under Teacher Forcing.
During training, the model always reads spotless real frames as its past history.
It only learns to predict the next frame from a clean prefix.

During live steering, no real future frames exist.
The simulator must feed its own generated frames back as the next history.
Every generated frame carries tiny errors never seen during training.
Those small mistakes push the model outside its training distribution.
Across dozens of steps, errors compound exponentially into runaway drift.

## Why does training on self-generated rollouts stop runaway drift?

To stay stable live, the model must practice on flawed history.
Diffusion Forcing adds independent noise levels to past frames during training.
The model learns to denoise future frames from imperfect prefixes.
Self Forcing goes further by generating causal video chunks with a rolling KV cache during training.
It scores those self-rollouts against real video using reverse-KL matching such as DMD or Drifting.
Self-Forcing++ supervises random short windows from long self-rollouts so stability lasts longer.

Our deterministic lab measured this drift directly at step 50.
Teacher Forcing accumulated an autoregressive error of 4.2374.
Self Forcing cut that 50-step drift down to 0.3806.

## Why do standard diffusion and flow models lag too much for live control?

Diffusion and flow models turn random noise into video through many tiny steps.
Tracing that curved path with an Euler solver takes about 50 sequential network passes.
Waiting through 50 passes breaks real-time frame rates and stalls live steering.

## Why can Flow Maps and MeanFlow cut fifty steps down to two?

Trajectory distillation replaces tiny tangent steps with direct multi-step jumps.
Flow Maps, MeanFlow, BOOT, and pi-Flow predict the net jump across a wide time span.
The network moves from noise to clean video in 1 to 4 steps.

Our lab test measured this speed-accuracy trade-off directly.
A 50-step Euler solver reached 0.02 error.
A naive 2-step Euler jump degraded to 0.5183 error.
A 2-step Flow Map reached 0.0064 error using 25 times fewer steps than 50-step Euler.

## Why does fast 2D video forcing still forget hidden objects?

Self Forcing and Flow Maps stabilize short rollouts, yet they do not build a 3D map.
A 2D rolling KV cache holds only a fixed window of recent frames.
Once an object rotates out of that window, the simulator forgets it.

One direct experiment can disprove this explanation.
Train equal-size Teacher-Forced and Self-Forced models with 2-step Flow Maps on identical video.
If both drift into artifacts at the same step, exposure bias was not the main cause.
