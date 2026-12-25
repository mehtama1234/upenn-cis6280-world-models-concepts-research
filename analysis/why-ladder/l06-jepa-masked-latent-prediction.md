---
id: "course_concept:cis6280-l06-jepa-masked-latent-prediction"
title: "Self-Supervised Representations II: JEPA and Masked Latent Prediction"
source: "raw-material/extracted/lecture-06-representation-learning-ii.txt"
sha256: "5cf14b5078b0a8caeadd31fba49bc8d2bbdbfe46bb251f491969ee191e12952d"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Self-Supervised Representations II: JEPA and Masked Latent Prediction

Rebuilding raw camera pixels forces a learner to predict every shadow and background speck. Predicting compact feature summaries instead lets the encoder drop irrelevant visual noise. Yet predicting your own learned target creates a severe proxy gap. Without safeguards, the network cheats by giving the exact same summary for every picture.

## Why Does Pixel Reconstruction Waste Capacity on Irrelevant Background?

Pixel squared error weights every pixel in a camera frame equally. In a robot scene, 9,000 background pixels outweigh 100 contact pixels by a factor of 90. The encoder spends most of its capacity copying background texture instead of tracking object contact.

Deterministic pixel squared error also blurs uncertain futures. When two sharp outcomes are possible, squared error averages them into a fuzzy mean.

Deterministic verification in `lab01_latent_jepa` measures this exact gap. With an `18.61x` distractor variance ratio, pixel reconstruction captures `0` of `2` controllable dimensions. Its planning MSE sits at `1.0`. Action-conditioned latent prediction captures `2` of `2` controllable dimensions with planning MSE `0.0001`.

## Why Does Predicting a Learned Feature Target Open a Collapse Cheat?

A Joint-Embedding Predictive Architecture, or JEPA, predicts in feature space instead of pixel space. An encoder turns visible image regions into compact vectors. A predictor then guesses the hidden target's feature vector from that visible context.

Many modern methods share this learned-target design. Examples include DINO, BYOL, data2vec, I-JEPA, V-JEPA, VICReg, and LeJEPA.

Because the target comes from a learning network with no negative pairs, a proxy gap opens. Suppose the encoder outputs one constant vector for every input picture. The predictor matches that constant with zero error. Training loss hits zero while all scene information vanishes.

This proxy gap is the root limit of learned-target learning. Zero prediction error never proves useful features unless collapse is actively blocked.

## Why Can an Asymmetric Teacher Stop Collapse Without Negative Pairs?

Self-distillation methods such as DINO, BYOL, data2vec, and I-JEPA break symmetry between student and teacher. They stop gradients from flowing through the teacher network. They also update teacher weights slowly as an exponential moving average of student weights.

DINO adds two balancing moves on its `K`-slot output distribution:

- Centering subtracts a running mean bias so one slot cannot swallow every image.
- Sharpening lowers teacher temperature so outputs cannot flatten into a uniform tie.

I-JEPA applies this stopped EMA teacher to masked image blocks. Its predictor guesses normalized teacher features of masked blocks from visible context. V-JEPA extends this idea to video with an L1 feature loss. In V-JEPA 2.1, ablations shift SSv2 from `72.8` to `72.1` while raising ADE20K mIoU from `22.2` to `38.6`.

## Why Do Variance and Covariance Checks Still Fail Against Outliers?

A second family penalizes collapsed batches directly without an EMA teacher. VICReg and VCReg add a variance floor on every feature coordinate. They also penalize off-diagonal covariance across pairs of coordinates.

Second-order statistics alone can still be gamed. Lecture 6 gives an exact 200-image counterexample:

- Place 196 image embeddings right at the origin `(0, 0)`.
- Place just 4 extreme outliers at `(±sqrt(199/2), 0)` and `(0, ±sqrt(199/2))`.

The sample covariance equals the identity matrix `I_2`. Both the variance penalty and covariance penalty read zero. Yet 98 percent of the images collapsed to one single point.

VCReg also hits a steep memory wall on dense video clips. Forming an `M x M` covariance matrix scales as `O(B M^2)`. For `M = 802,816` dense video features, storing that matrix takes roughly `2.6 TB`.

## Why Does Sketched Gaussian Regularization Catch Concentration Cheaply?

SIGReg, introduced in LeJEPA (2025), checks full distribution shape instead of only variance and covariance. It projects a batch of `B` embeddings onto `K` random unit directions. It then penalizes each 1D column's mismatch against a standard Gaussian bell curve.

Piling 196 points at zero with 4 distant outliers fails this 1D shape test right away. SIGReg costs only `O(B M K)` instead of `O(B M^2)`. Distributed training only needs to share tiny 1D sums across workers.

## Why Is Masked Video Completion Not Automatically a Causal World Model?

Masked video models such as V-JEPA can see visible frames both before and after a masked hole. That builds strong visual representations. Yet a real robot controller cannot peek into future frames.

Causal forecasting models such as LeWorldModel close that gap. They predict the next feature state strictly from past frames and past actions. Training combines future feature prediction error with a weighted SIGReg penalty.

## A Concrete Worked Example

Suppose a team trains a 2D encoder on 200 robot frames using feature agreement plus VCReg. The encoder sends 196 frames to `(0, 0)` and 4 frames to `(±9.97, 0)` and `(0, ±9.97)`. Both `R_V` and `R_C` equal zero. Training logs look clean while 98 percent of scenes are identical.

Switching to SIGReg projects those 200 vectors onto `K` random lines. Along every line, 98 percent of points pile at zero. The 1D Gaussian mismatch spikes and forces the encoder to spread all 200 frames smoothly.

## What Would Prove This Explanation Wrong?

First, train a learned-target encoder with feature agreement alone. Turn off EMA asymmetry, stop-gradient, and SIGReg. If embeddings stay non-collapsed and retain spatial layout without safeguards, the collapse claim fails.

Second, test SIGReg features on frozen spatial, motion-direction, and action-conditioned probes. Even a clean Gaussian spread fails if it encodes irrelevant background noise instead of control variables. Low training loss never replaces downstream task probes.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-06-representation-learning-ii.txt` (pages 7–72, complete read).
- Lab verification: `data/exports/lab-verification-results.json` (`lab01_latent_jepa`).
- Key sections: pixel MSE 90x weight (pages 7–9), JEPA collapse (pages 23–26), DINO and I-JEPA (pages 27–50), VCReg counterexample and SIGReg (pages 52–66), and LeWorldModel (pages 69–72).
- Boundary: avoiding collapse does not prove task relevance, and masked completion differs from causal forecasting.
