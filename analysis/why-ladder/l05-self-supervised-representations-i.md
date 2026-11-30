# Self-Supervised Representations I: Learning Visual Structure Without Labels

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l05-self-supervised-representations-i`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-05-representation-learning-i.txt`
- **SHA-256:** `7210f056d916da5d4afedab8a7da824be9ef8bc7713da4b173a053471053c630`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of requiring human category labels or task rewards for every video frame, self-supervised representation learning constructs training targets directly from unlabeled data—either by altering or hiding parts of an image and predicting the original content or structure (RotNet, Jigsaw, DAE, MAE, AIM, AIMv2) or by pairing two augmented views of the same example and distinguishing them from competing negatives (SimCLR, CLIP, SigLIP)—then evaluates frozen features with linear or attentive probes.
2. **Why it helps:** Hiding a large portion of an image or distorting two crops of the same scene removes trivial copying shortcuts (such as matching adjacent tile edges or raw color histograms), forcing the encoder to extract geometric, part-layout, and object-level cues that predict missing regions or identify matching views across distortions.
3. **Why that matters (`sample_support` limit):** World models need dense spatial details—object pose, contact points, occlusion, and motion—across huge streams of experience where manually labeling every variable in every frame is prohibitively costly and sparse rewards cover only one narrow task. Self-supervised targets turn raw unlabeled observations into abundant training supervision.
4. **Simple picture:** Imagine learning how a bicycle is built without a textbook: you cover three-quarters of a photo with sticky notes and sketch the missing pieces from the visible wheel and handlebar, or you shuffle two differently lit snapshots of the same bike into a pile of other bikes and practice spotting which two show the same machine.
5. **Disproof test:** Freeze an encoder trained with a chosen self-supervised task (such as MAE or SimCLR) and fit a matched linear or attentive readout on unseen PushT or robot contact scenes: if removing a shortcut (like adding a gap between Jigsaw tiles or jittering crop colors) lowers downstream detection or pose readout instead of raising it, or if the frozen features cannot separate left-stem from right-crossbar contact any better than raw pixels, the chosen pretext task is not capturing the needed spatial structure.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `clues`, `hiding`, `shortcut`, `matching`, `detail`
- **Question & purpose:** How can a system learn useful visual descriptions of where objects are and how they sit when nobody labels every picture?
- **Plain answer:** You turn the unlabeled picture itself into a quiz. One way is hiding part of the scene so the learner must use visible clues to fill in the missing detail. Another way is showing two altered views of the same scene and asking which two belong together by matching them against other pictures. Both quizzes only teach useful structure when you block every easy shortcut. If the learner can cheat by copying nearby edges or matching plain color tint, it never learns real shape or layout.
- **Answer-changing condition:** If the quiz hides too little, simple copying works; if it hides too much, only blind guessing remains. It also fails if the quiz deletes a detail a later job needs, such as color for a traffic light or angle for a robot push.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Studying for a geography test by covering most of a map and naming the hidden towns from the rivers and roads that remain, rather than staring at the full labeled map.
- **What the analogy does NOT preserve:** A student studying a map already knows which towns and roads matter for the exam, whereas a visual reconstruction loss weights every hidden patch equally and can spend capacity on irrelevant background texture rather than a tiny robot contact point; likewise, view matching can accidentally push apart two nearly identical frames from the same video because they carry different IDs.
- **Unfamiliar transfer puzzle:** An audio engineer has thousands of hours of unlabeled factory-machine recordings and wants features that spot loose bearings before they break. If the engineer masks out only 1 millisecond of sound at a time and trains a model to fill the gap, why might the learned features fail to detect worn bearings?
- **Same mechanism:** Masking a 1-millisecond gap leaves a local copying shortcut—simple smooth interpolation from neighboring samples solves the quiz without ever encoding machine rhythm or bearing wear—just as Jigsaw with no gap between tiles achieves 98% puzzle score yet drops VOC detection from 52.6 to 47.7 mAP.

### Transfer Rubric

- **Strong:** Identifies that a 1-millisecond mask allows trivial local interpolation (a copying shortcut), so low training error does not force the encoder to capture longer-term bearing vibration patterns; proposes masking longer spans or contrasting shifted clips while testing frozen features on a labeled bearing-fault probe.
- **Partial:** Notes that 1 millisecond is too short or too easy, but does not explain why solving an easy quiz fails to encode diagnostic structure or how to verify usefulness with a frozen downstream probe.
- **Misconception:** Claims that lower reconstruction error on the 1-millisecond quiz automatically means a better representation, or assumes more data alone fixes a shortcut-ridden pretext task.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Pretext Task & Reconstruction (RotNet, Jigsaw, DAE, MAE, AIM, AIMv2)** | A self-made quiz built from unlabeled data—predicting applied rotation, tile permutation, clean pixels from corrupted inputs, masked patches (MAE, 75%–80% masked), or the next scan-order patch (AIM/AIMv2)—so the encoder must preserve scene clues. |
| **Contrastive Learning & InfoNCE (SimCLR, CLIP, SigLIP)** | A matching quiz that pulls two views of one example (or an image and its caption) closer in cosine similarity while pushing competing batch negatives apart, using temperature-scaled softmax (InfoNCE) or independent binary pair scores (SigLIP). |
| **Linear vs. Attentive Probing** | Freezing the pretrained encoder and training either a fixed-pooling linear head or a learned attention-weighted readout on task labels to measure how easily a specific variable (like orientation) can be read out. |
| **Invariance vs. Equivariance** | Invariance ignores a change (E(To) ≈ E(o), keeping object identity across lighting), while equivariance tracks the change predictably (E(To) ≈ ρ(T)E(o), keeping object orientation readable). |
| **False Negative & Collapse** | Collapse happens when pulling positives together without negatives maps every input to one constant vector; a false negative happens when the sampler pushes apart two different frames (such as adjacent robot video frames) that share task-relevant structure. |

### Evidence Boundaries

- **Boundaries:** The lecture establishes how reconstruction and contrastive objectives shape representations and how frozen probes test accessibility; it explicitly notes that a failed linear probe does not prove information is absent, that pretext accuracy does not guarantee downstream transfer, and that learning static features alone does not yet provide action-conditioned dynamics.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3–5: PushT scene (pusher, T-shaped block, target pose); representation e = E_phi(o) vs. Markov state p(s_{t+1} | s_{0:t}, a_{0:t}) = p(s_{t+1} | s_t, a_t).
  - Pages 6–9: Polar vs. Cartesian readout; linear probing y_hat = W e + b for orientation y = (cos alpha, sin alpha); global vs. local patch features and attentive probing (El-Nouby et al., AIM 2024, Eq. 4).
  - Pages 11–13: Finn et al. Deep Spatial Autoencoders (ICRA 2016) contact-point schematic (stem vs. crossbar push); nuisance as task-dependent; invariance E(To) ≈ E(o) vs. equivariance E(To) ≈ rho(T)E(o).
  - Pages 16–26: Unlabeled experience motivation; three SSL families (Reconstruction, Contrastive, Learned targets); RotNet (2018), Doersch et al. (2015), Jigsaw (2016) controlled table: no gap = 98% Jigsaw / 47.7 VOC mAP vs. gap = 88% Jigsaw / 52.6 VOC mAP.
  - Pages 30–45: Denoising Autoencoders (Vincent et al., 2008), MAE (He et al., 2022) 75%–80% masking with masked-only MSE loss, AIM (2024) causal prefix S=2 patch scan, AIMv2 (CVPR 2025) L = L_text + alpha L_img, and limits of pixel reconstruction.
  - Pages 46–59: SimCLR (Chen et al., 2020) color-shortcut demo, InfoNCE loss l_{i,j} = -log(exp(s_{i,j}/tau) / sum_{k!=i} exp(s_{i,k}/tau)) with gradient (p_k - 1[k=+])/tau, constant collapse without negatives, false negatives in robot video, 100-GPU all-gather (51,200 vectors), CLIP (2021), and SigLIP (2023) pairwise sigmoid loss l_{i,j} = -log sigma(y_{i,j}(a s_{i,j} + b)).
