# upenn-cis6280-world-models-concepts-research — Why Scoring How Believable a Predicted Future Is Matters for Safe Planning

---
title: "When Two Futures Are Possible, Averaging Them Creates an Impossible Blurry Middle"
slug: "normalizing-flows-for-world-models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# When Two Futures Are Possible, Averaging Them Creates an Impossible Blurry Middle

Diffusion and flow-matching models draw sharp images and clips. Yet they cannot cheaply tell a planner how probable one candidate state really is. Normalizing flows restore exact one-pass probability density by keeping every layer invertible. This survey traces the CIS 6280 normalizing-flows special topic from triangular Jacobians to STARFlow and NFWM.

Verified local sources:
- `raw-material/extracted/special-topic-normalizing-flows-world-models.txt`
- `papers/CATALOG.md`
- `papers/findings-ledger.json`
- `data/exports/lab-verification-results.json` (`lab07_normalizing_flow_ood_likelihood`)

## Iterative Diffusion Models Draw Sharp Frames Yet Cannot Cheaply Score Whether a Planned State Is Real

A world model inside a planner must do more than draw crisp pictures. Suppose an optimizer proposes a candidate next state $x_{t+1}$ given history $h_t$ and action $a_t$. The planner needs its exact log-likelihood $\log p_\theta(x_{t+1} \mid h_t, a_t)$.

Without that score, the planner cannot separate a genuine physical outcome from an out-of-distribution invented state. Diffusion and flow-matching models sample by integrating an ordinary or random-noise differential equation across many steps.

Computing an exact continuous log-likelihood through those models requires costly trace estimation across the full path. That cost is too slow inside a live search loop. Planners therefore lose a direct numerical guard against simulator exploits.

The root limit is information access. The model holds an implicit density over future states, yet cannot read out exact probabilities in one pass.

## Triangular Jacobians Turn Exact Continuous Probability Scoring Into a Single Fast Pass

Normalizing flows map complex data directly to a simple Gaussian base distribution through a stack of invertible functions. By the change-of-variables rule, exact log-likelihood equals the base Gaussian log-density plus the log absolute determinant of the first-derivative matrix.

For a general dense matrix, computing a determinant takes cubic time. Cubic time is far too slow for images or video frames.

Architectures such as Real NVP, MAF, and sequential attention-based flows, solve this with a structural rule. They design every invertible block to have a triangular first-derivative matrix.

The determinant of any triangular matrix is simply the product of its diagonal entries. Multiplying diagonal entries takes linear time in one forward pass.

That design gives exact continuous log-likelihood without iterative trace estimation. It also preserves an exact two-way map between data frames and Gaussian noise.

## Sharp Natural Images Sit on Thin Manifolds That Cause Naive Continuous Flows to Blow Up

Natural images do not fill the full high-dimensional pixel space. They sit on thin, low-dimensional manifolds inside it. When an exact continuous flow fits sharp data directly, it tries to pack infinite probability density onto those thin surfaces.

Training gradients then blow up, and the learned density turns unstable. The CIS 6280 special topic shows how modern flows fix this with two paired steps.

First, training adds a calibrated amount of noise to the input images. That spreads the target distribution smoothly across full space.

Second, at generation time, the model runs a Tweedie denoising step at the output. That step strips away the small added noise cleanly.

This pairing stabilizes likelihood training while keeping exact invertible density evaluation on the noise-augmented space. A disproof test removes calibrated noise augmentation on high-resolution images and checks whether training log-likelihood diverges.

## Sequential Attention Flows Match Diffusion Visual Quality Without Giving Up Exact Density

For years, normalizing flows trailed diffusion models in visual quality. Simple coupling layers had weak expressive capacity. TARFlow and STARFlow replace small convolutional couplings with sequential attention blocks.

STARFlow stacks three or more alternating sequential attention blocks. Every image patch attends across the image while keeping the full first-derivative matrix strictly triangular.

The empirical milestones in the 90-slide special topic show that invertible models now match strong visual benchmarks. STARFlow reaches an image `FID` of `2.40`.

Extending the method to video under compute-optimal scaling, STARFlow-V reaches `VBench` scores of `78.67` and `79.70`. STARFlow2 further refines these invertible blocks.

## Exact Probability Density Keeps Split Valid Paths Sharp and Rejects Blurred Obstacle Crossings

Some physical tasks have two valid future branches, such as dodging left or dodging right around a barrier. A mean-squared-error predictor averages the two valid branches together. That average lands straight inside the barrier, which is physically impossible.

An exact-likelihood flow instead places high density on each valid branch. It places very low density on the impossible middle.

Lab 07 (`lab07_normalizing_flow_ood_likelihood`) verifies this separation numerically on a multimodal branching test. A valid branch outcome earns an exact log-likelihood of `-0.562`.

A blurred mode-averaged middle drops to `-16.196`. That leaves a sharp margin of `15.633` log-units between valid and averaged states.

An out-of-distribution teleport state drops even further to `-65.868`. By thresholding exact log-likelihood in one pass, a planner blocks both blurred averages and impossible teleports.

This claim would be disproved if an impossible teleport scored higher log-likelihood than a valid branch.

## Exact Likelihood Needs Inverse-Dynamics Shaping So Actions Steer Cleanly Through Latent Space

Exact likelihood guarantees that a flow assigns high probability to real frames. It does not guarantee that its latent directions line up cleanly with robot actions. The special topic proves this in Normalizing Flow World Models, or NFWM.

Plain likelihood matching leaves controllable action directions tangled with irrelevant visual shifts. Adding inverse-dynamics geometry shaping aligns latent movement with the actions that caused each transition.

On Push-T control, that single geometric change lifts planning success from `34%` to `86%`. On multimodal branching tasks including Teleport and Flappy Bird, NFWM keeps separate sharp densities.

It achieves a 6-step Flappy Bird collision readout of `0.97`, compared to `0.05` to `0.07` for baseline world models. Removing inverse-dynamics shaping drops Push-T success right back toward `34%`, which directly tests its role.

## Invertible Flows Still Carry Tight Architecture and Robotics Compute Constraints

The 90-slide special topic verifies strong visual quality alongside major control gains. STARFlow hits `FID 2.40`, and STARFlow-V hits `VBench 78.67` and `79.70`. NFWM lifts Push-T from `34%` to `86%` and reaches `0.97` collision readout on Flappy Bird.

The slides also mark clear limits where the field stays early. Invertible attention blocks carry heavier architectural constraints and compute overhead than unconstrained diffusion attention models.

Large-scale 3D, 4D, and real physical-robot deployments using normalizing flows also remain earlier than latent diffusion systems. Today, their clearest verified role is exact one-pass uncertainty scoring and out-of-distribution rejection.

---

---
id: domain_synthesis:normalizing-flows-for-world-models
title: "Why Exact Likelihood Scoring Stops Planners From Exploiting Hallucinations"
source: "research/deep-surveys/normalizing-flows-for-world-models.md"
source_sha256: "934ee0265cf74cce8c953f00fbfaf101e2f5b619e055f2fe1038182bd20c1403"
inspection_scope: "complete_source_read"
fundamental_limit: "information"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Exact Likelihood Scoring Stops Planners From Exploiting Hallucinations

Most generative video world models draw sharp future frames, yet cannot cheaply score how probable a candidate state is. That blind spot lets optimizers chase impossible hallucinations or blur distinct future branches.

This brief draws on the 90-slide CIS 6280 Special Topic on Normalizing Flows for World Models. It explains why exact invertible density scoring protects planning.

## Why do sample-only generators leave planners blind to hallucinations?

Diffusion and flow-matching models generate crisp samples, yet exact continuous log-likelihood needs costly ODE divergence integration. Variational autoencoders (VAEs) supply only a loose lower bound.

This creates an `information` limit during planning. Without a cheap exact density score, an optimizer cannot separate real training support from out-of-distribution hallucinations.

Mean-squared error predictors fail differently. When a block can slip left or right equally, MSE averages both branches into an impossible blurred middle.

## Why do triangular Jacobians make exact density scoring cheap?

Autoregressive Transformer normalizing flows—TARFlow, STARFlow, STARFlow-V, and NFWM—stack invertible blocks with triangular Jacobians. Under exact change of variables, the log-determinant costs only a diagonal sum in one pass.

Because the map between data and base Gaussian noise is strictly one-to-one and reversible, the model draws sharp branches and evaluates exact log-likelihood immediately.

Noise-augmented negative log-likelihood training paired with Tweedie denoising closes the historical visual quality gap. STARFlow hits FID `2.40`, and STARFlow-V reaches VBench `78.67` and `79.70`.

## Why does inverse-dynamics geometry shaping lift control success?

Exact density alone does not guarantee that latent coordinates align with controllable physical actions. NFWM adds inverse-dynamics geometry shaping so nearby flow coordinates match real action transitions.

That alignment delivers sharp gains in the Special Topic benchmarks. Push-T manipulation success rises from `34%` to `86%`. Flappy Bird 6-step collision readout climbs to `0.97` versus `0.05`–`0.07` baselines.

## Why does the verification lab confirm exact branch separation?

In `lab07_normalizing_flow_ood_likelihood` (`data/exports/lab-verification-results.json`), an exact-likelihood flow scores three candidate future states:

- **Valid multimodal branch:** log-likelihood `-0.562`.
- **Impossible mode-averaged blur:** log-likelihood `-16.196` (margin `15.633` below valid branches).
- **Out-of-distribution teleport:** log-likelihood `-65.868`.

Exact density scoring rejects blurred averages and hallucinated teleports in one forward pass. Planners gain a direct numerical guard against impossible states.

## Why do invertible flow world models still face scaling limits?

Invertible autoregressive blocks enforce stricter structural constraints than unconstrained diffusion Transformers (DiTs). They carry higher per-layer overhead and have less mature tooling for large-scale 3D robotics.

Exact likelihood calibration also depends on training data coverage and the chosen noise-augmentation scale.

Out-of-support transitions still require empirical calibration checks before deployment.

## Why does this transfer to tabletop planning and how can it be disproved?

Consider a tabletop planner that finds a fake action sequence making a sample-only simulator teleport an object to the target. Lowering visual FID on a sample-only model will not block that loophole.

An invertible flow world model with inverse-dynamics shaping rejects low-density teleports in one pass. It also aligns latent directions with real physical moves.

This claim would be disproved if an exact-likelihood flow failed to beat an equal-size diffusion model at flagging hallucinations or preserving multimodal branches.

The 90-slide Special Topic does not establish 3D robot superiority over diffusion WAMs. Large-scale 3D physical robotics benchmarks remain open.
