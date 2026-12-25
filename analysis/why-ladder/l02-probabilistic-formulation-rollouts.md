---
id: "course_concept:cis6280-l02-probabilistic-formulation-rollouts"
title: "Probabilistic World Models: From Historical Roots to Latent Transitions"
source: "raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt"
sha256: "1f83531bd4cbdfd6f1270b1e1416fc3ebf66f6c6dc12c22ed61aa2835bc65029"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Probabilistic World Models: From Historical Roots to Latent Transitions

When a robot pushes a block, the same camera views and same push can still give different results. Hidden details such as surface grip, mass, or exact contact angle stay outside the image. A probabilistic world model handles this missing information. It predicts odds over possible futures instead of forcing one single guess.

## Why Did Five Separate Fields Converge on World Models?

Modern world modeling grew from five older research lines. Each field hit the same need for an internal predictive model:

- Cognitive science: Kenneth Craik proposed internal surrogates in 1943. Edward Tolman showed cognitive maps in 1948. Philip Johnson-Laird studied mental models in 1983.
- Cybernetics and state estimation: Norbert Wiener studied feedback in 1948. Richard Bellman framed transitions in 1957. Rudolf Kalman separated hidden state from noisy readings in 1960. Conant and Ashby stated the Good Regulator Theorem in 1970.
- Planning and system identification: Shakey and STRIPS used symbolic rules in 1971. Model Predictive Control began in 1978. SLAM mapped unknown spaces from 1985 to 2006.
- Imagined trials in control: Richard Sutton built Dyna in 1990. Jurgen Schmidhuber trained differentiable environment models in 1990. Jordan and Rumelhart used forward models in 1992. PILCO solved control in 17.5 seconds of real interaction in 2011 using uncertainty-aware rollouts.
- Deep latent models: Oh et al. and E2C appeared in 2015. Ha and Schmidhuber built V-M-C in 2018. PlaNet, Dreamer, MuZero, JEPA, Genie 3, and Marble followed through 2025.

Every lineage found that reliable control needs a state summary and a consequence predictor.

## Why Compress Past Observations into a Latent Predictive State?

History `h_t` holds all past observations up to time `t` and all past actions before time `t`. The candidate next action `a_t` stays outside `h_t`. That separation lets us test different candidate moves from the exact same history.

Storing every raw pixel from the past is slow and noisy. An encoder `E_theta(h_t)` compresses history into a compact vector `z_t`. This vector is called the latent predictive state. A latent state is a hidden numerical summary that keeps details needed for forecasting.

Different network types build this summary in different ways. An MLP ignores image grids. A CNN reads spatial layout in one frame without tracking time. An RNN carries recurrent memory across steps. A Transformer uses self-attention to connect distant frames directly.

## Why Must a World Model Output Odds Instead of One Single Guess?

A single deterministic guess assumes visible history fixes the future completely. Physical scenes break that assumption because of a root information limit.

Camera views omit hidden friction, object weight, and motion outside the frame. Given the same visible history and same push, a block may stick, slide partway, or topple.

Forcing one single guess under squared error averages those valid outcomes together. That average lands in an impossible middle spot. Outputting a conditional probability distribution `p_theta(Y_{t+1:t+H} | z_t, a_{t:t+H-1})` fixes this. It spreads probability across every future consistent with the hidden details.

## Why Train World Models with Negative Log-Likelihood?

Negative log-likelihood, or NLL, scores how well a model assigns odds to real outcomes. After the real future `y` happens, we look up the probability the model gave `y`.

High assigned probability earns a small penalty. Near-zero assigned probability earns a huge penalty. For discrete outcomes, the model outputs category odds via a softmax layer. For continuous outcomes, it often predicts a Gaussian mean and variance.

Minimizing NLL forces the model to cover every outcome that actually occurs. It cannot ignore real failure branches without taking severe penalties.

## Why Does a Forward Model Avoid the Ambiguity of an Inverse Model?

A forward model takes the current state and a candidate action. It then predicts what happens next. An inverse model works backward from a desired goal to output one action.

Inverse models break when several distinct actions solve the same goal. Suppose a robot can walk left or right around a pillar. Averaging those two valid moves sends the robot straight into the pillar. Forward models score each candidate move separately and keep their consequences distinct.

World models also support three action interfaces. Action-free models watch passively. Supplied-action models predict consequences for planning. Joint world-action models predict future scenes and actions together.

## A Concrete Worked Example

Consider pushing a blue block across a wooden table with unknown grip. History `h_t` holds the last three camera views and two arm commands. The encoder compresses `h_t` into latent state `z_t`.

We test one forward push `a_t`. Because friction is hidden, the block sticks 30 percent of the time. It slides halfway 50 percent of the time. It tips over 20 percent of the time. A single-guess model predicts an average position that rarely happens. A probabilistic world model predicts odds over all three outcomes and achieves much lower NLL.

Note one structural detail for horizon `H`. Defining a multi-step target sequence `Y_{t+1:t+H}` does not force step-by-step recursion. A model can predict the whole sequence directly or factor it step by step.

## What Would Prove This Explanation Wrong?

Push identical visible block towers repeatedly on tables with unmeasured friction. Train a deterministic single-guess model and a conditional probability model on the same trials. If the deterministic predictor matches the probability model's log-likelihood on held-out trials, then predicting odds is unnecessary.

If every hidden physical detail were measured exactly and rules had zero randomness, one exact guess would suffice.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt` (pages 4–80, complete read).
- Key sections: historical roots from Craik to deep models (pages 4–40), neural building blocks (pages 42–57), and probabilistic formulation, NLL, and the blue-block example (pages 58–80).
- Boundary: this lecture defines the probabilistic interface and NLL loss. Executable simulators and exact Bayesian state filtering follow in Lectures 3 and 4.
