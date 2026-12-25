---
id: "course_concept:cis6280-l05-self-supervised-representations-i"
title: "Self-Supervised Representations I: Learning Visual Structure Without Labels"
source: "raw-material/extracted/lecture-05-representation-learning-i.txt"
sha256: "7210f056d916da5d4afedab8a7da824be9ef8bc7713da4b173a053471053c630"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Self-Supervised Representations I: Learning Visual Structure Without Labels

World models need visual features that track object position, angle, and contact points. Hand-labeling every variable across millions of robot frames costs far too much. Self-supervised learning solves this sample-support limit by turning unlabeled images into training quizzes.

## Why Cannot Hand Labels or Task Rewards Supply Enough Visual Supervision?

Supervised learning requires human labels for every image. Reinforcement learning rewards often arrive only once at the end of a long task. Neither source supplies dense spatial supervision across raw video streams.

That shortage is a root sample-support limit. In PushT, an encoder `e = E_phi(o)` must extract the pusher, the T-block, and the contact point. Finn et al. showed in 2016 that pushing a T-block stem causes a totally different spin than pushing its crossbar.

Self-supervised learning generates free targets straight from unlabeled data. Three main families exist: reconstruction, contrastive matching, and learned targets. This lecture covers reconstruction, contrastive matching, and frozen feature evaluation.

## Why Does Blocking Easy Shortcuts Decide Whether a Pretext Quiz Works?

A pretext task is a self-made quiz built from unlabeled pictures. Early quizzes predicted image rotation (RotNet) or unscrambled shuffled tiles (Jigsaw). Later methods rebuilt clean pixels from noisy inputs (Denoising Autoencoders).

Masked Autoencoders (MAE) hide 75 to 80 percent of image patches and rebuild only the missing pixels. AIM and AIMv2 predict the next patch in scan order, with AIMv2 combining text and image losses (`L = L_text + alpha L_img`).

Every quiz fails if an easy copying shortcut stays open. In Jigsaw, touching tiles let the encoder match raw edge pixels without learning object shape.

Lecture 5 reports a controlled Jigsaw test that proves this point:

- No gap between tiles: 98 percent Jigsaw quiz accuracy, yet only 47.7 VOC detection mAP.
- Small gap between tiles: 88 percent Jigsaw quiz accuracy, yet 52.6 VOC detection mAP.

A higher quiz score is worthless when the learner solves it by cheating.

## Why Must Contrastive Matching Pair Positive Views with Competing Negatives?

Contrastive learning creates two altered views of one image and pulls their features together. SimCLR matches two cropped views of one photo. CLIP and SigLIP match an image with its caption.

Pulling matching views together with no negatives causes instant constant collapse. The encoder outputs the exact same constant vector for every picture. Error hits zero while all scene structure vanishes.

InfoNCE prevents collapse by pushing each positive pair away from many batch negatives using temperature-scaled softmax. Even then, shortcuts still sneak in. Two crops from one photo share matching color histograms, so SimCLR needs strong color jitter to force shape learning.

Negative sampling introduces two practical limits:

- Batch scale: SimCLR needs huge negative pools, such as 100-GPU all-gather sharing 51,200 vectors. SigLIP avoids global softmax by scoring pairs independently with a sigmoid loss.
- False negatives: in robot video, adjacent frames look nearly identical, yet different frame IDs wrongly push similar physical states apart.

## Why Does a Good Representation Need Both Invariance and Equivariance?

What counts as nuisance depends strictly on the downstream job. Invariance ignores a change so `E(To)` stays close to `E(o)`. That helps keep object identity stable under shifting light.

Equivariance tracks a change predictably so `E(To)` transforms cleanly with `T`. For a robot pushing a T-block, dropping orientation destroys control. If a quiz builds invariance to color or rotation, later tasks needing traffic-light color or block angle will fail.

## Why Test Frozen Features with Linear and Attentive Probes?

To test whether features make physical variables readable, researchers freeze the encoder and train a small head on labeled test data. A linear probe fits `y_hat = W e + b`, for example predicting orientation as `(cos alpha, sin alpha)`.

Some variables live in local patches rather than one global average. An attentive probe, as in AIM (2024), learns attention weights over local patch tokens first. A strong probe confirms accessibility. However, a failed linear probe does not prove information is absent; it may sit nonlinearly inside the features.

## A Concrete Worked Example

Suppose an engineer trains an MAE encoder on unlabeled PushT frames by hiding 75 percent of patches. Because most patches are hidden, copying adjacent borders fails. The encoder must infer where the stem and crossbar continue behind the mask.

Next, the engineer freezes the encoder and fits a linear probe for block angle and an attentive probe for contact points. If the quiz worked, probes separate stem contact from crossbar contact cleanly. Yet if the table has busy background texture, equal per-pixel MSE still wastes capacity rebuilding background pixels.

## What Would Prove This Explanation Wrong?

Freeze encoders trained with Jigsaw, MAE, or SimCLR and fit matched probes on unseen PushT scenes. Remove a known shortcut blocker, such as removing the Jigsaw tile gap or SimCLR color jitter. If removing the blocker raises downstream pose and detection scores, the shortcut explanation fails.

If frozen features separate stem from crossbar contact no better than raw pixels, the pretext quiz failed to capture needed spatial structure.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-05-representation-learning-i.txt` (pages 3–59, complete read).
- Key sections: PushT readout and probing (pages 3–9), contact schematic and invariance versus equivariance (pages 11–13), Jigsaw gap table (pages 16–26), DAE, MAE, AIM, and AIMv2 (pages 30–45), and SimCLR, InfoNCE, false negatives, CLIP, and SigLIP (pages 46–59).
- Boundary: static visual features alone do not learn action-conditioned dynamics, and pixel loss weights background pixels equally with contact pixels.
