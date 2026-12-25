---
title: "A Robot That Only Looks Ahead a Few Steps Drives Straight Into a Dead End"
slug: "latent-planning-vs-imagined-policy-learning"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Robot That Only Looks Ahead a Few Steps Drives Straight Into a Dead End

Once an agent owns a learned latent world model, it faces a clear architectural choice. It can search over candidate action sequences live at every step. Or it can train a fast policy offline inside imagined rollouts. This survey traces Lectures 7, 9, and 10 from variational autoencoders to receding-horizon planners and Dreamer.

Verified local sources:
- `raw-material/extracted/lecture-07-generative-models-i.txt`
- `raw-material/extracted/lecture-09-planning-control-world-models.txt`
- `raw-material/extracted/lecture-10-policy-value-world-models.txt`
- `raw-material/resources/fetched/world-models-ha-amp-schmidhuber.txt`
- `raw-material/resources/fetched/dreamerv3-hafner-et-al.txt`
- `data/exports/lab-verification-results.json` (`lab06_horizon_myopia_dreamer`)

## An Overpowered Image Decoder Can Ignore Its Compact State Completely

Lecture 7 links single-step state-space models ($T = 0$) to Variational Autoencoders, or VAEs. A VAE trains an encoder $q_\phi(z \mid x)$ to map an image $x$ into a compact latent code $z$. A decoder then rebuilds $x$ from $z$. Training maximizes the evidence lower bound, or ELBO, using the reparameterization trick so gradients pass through sampling.

Lecture 7 splits the regularization penalty into two terms: mutual information plus marginal mismatch, written $I_q(X; Z) + D_{\text{KL}}(q_\phi(z)\,\|\,p(z))$. That split exposes a rate-distortion trade-off between compressing the code and keeping image detail.

When the decoder is very expressive, it can rebuild images on its own while ignoring $z$ completely. That failure is called posterior collapse. The encoder outputs pure prior noise so the penalty drops to zero, leaving zero useful state inside $z$.

Explicit VAEs also contrast with implicit generative adversarial networks. Those adversarial models play a minimax game and risk dropping whole data modes.

The root limit is information allocation inside a joint loss. A direct disproof test is simple. Freeze the encoder and check whether changing $z$ changes the decoder output. If the output barely moves, the latent code has collapsed.

## Strong Planners Actively Hunt for Unrealistic Loopholes Inside Imperfect Simulators

Lecture 7 reviews Ha and Schmidhuber's 2018 *World Models* system. It pairs a VAE image encoder with a mixture-density recurrent network, or MDN-RNN. That recurrent network predicts multimodal future latent states. A small linear controller then evolves via CMA-ES entirely inside imagined rollouts.

Training purely inside a learned simulator exposes an incentive gap called model exploitation. Any strong optimizer hunts for actions that maximize the simulator's predicted reward.

If the learned transition model holds an unrealistic loophole, the optimizer actively drives the agent into that false state. The policy earns high imagined scores while failing immediately in the real environment.

This happens because the learned dynamics were never grounded in those unseen states. Testing an imagined-only policy directly in the real environment separates genuine skill from simulator exploits.

## Executing Only the First Few Planned Steps Lets Live Sensors Cancel Model Drift

Lecture 9 contrasts exact quadratic planning in Linear-Gaussian models against nonlinear latent planning. In a nonlinear world, small model errors grow rapidly during a long open-loop action script. Receding-horizon Model Predictive Control, or MPC, bounds that error.

At each tick, the planner searches over a future horizon of $H$ steps to find a strong action sequence. Instead of running all $H$ steps blindly, the robot executes only the first $K \le H$ actions.

It then collects a fresh real reading, updates its state, and replans from scratch. For example, LeWorldModel plans with $H = K = 5$ macro-steps. That equals `25` underlying environment steps.

Re-observing reality resets accumulated prediction drift on every cycle. If a learned model had zero transition error, replanning would be unnecessary. Open-loop execution would then match closed-loop MPC.

## Searching Thousands of Candidate Moves Live Is Too Slow to Catch a Falling Cup

Gradient-based action search inside a nonlinear neural simulator often gets stuck in poor local minima. Lecture 9 also notes that averaging over stochastic transitions creates Jensen's inequality gaps in action gradients. Many latent world models therefore use derivative-free sampling planners.

The Cross-Entropy Method, or CEM, samples $N$ random action sequences. It rolls each sequence out over horizon $H$ across $M$ ensemble or stochastic draws. CEM ranks their returns, keeps the top $N_e$ elite sequences, and refits its sampling distribution for $I$ rounds.

Model Predictive Path Integral control, or MPPI, similarly reweights sampled perturbations using exponential cost weights. Every single decision tick pays a compute bill of $I \times N \times M \times H$ world-model steps.

In LeWorldModel, using $N = 300$, $N_e = 30$, $H = 5$, and `30` CEM rounds costs `45,000` rollout steps per tick when $M = 1$. That waiting and compute limit makes deep online search too slow for fast real-time robots.

## Cutting Off Search Early Tricks a Planner Into Chasing Small Immediate Payoffs

Cutting the planning horizon $H$ lowers online compute and avoids compounding drift. However, a short horizon creates a strict boundary constraint called horizon myopia. The planner cannot see large rewards or heavy penalties sitting past step $H$.

Lecture 10 and Lab 06 (`lab06_horizon_myopia_dreamer`) prove this with a worked numerical test. The horizon is $H = 2$ and the discount is $\gamma = 0.9$. Plan A yields immediate rewards `(5, 0)` during the two visible steps and ends in a state with future value `0`.

Plan B yields immediate rewards `(0, 0)` during the two visible steps. Yet it reaches a state with future value `10`. A myopic planner that ignores everything past step `2` scores Plan A at `5.0` and Plan B at `0.0`.

It greedily picks Plan A and loses the larger long-term payoff. Adding a learned terminal value critic $V_\psi(x_H)$ evaluates the state at the horizon boundary.

With tail-value bootstrapping, Plan A still scores `5.0`. Plan B now scores $0.9^2 \times 10 = 8.1$. That single addition flips the decision from Plan A to Plan B. If all task rewards occurred inside $H = 2$ steps and terminal values were always zero, adding $V_\psi(x_H)$ would never change a choice.

## Compiling Repeated Imagined Search Into Policy Weights Meets Live Control Clocks

Lecture 10 introduces Dreamer to remove both the `45,000`-step online search bill and short-horizon myopia. Instead of running CEM at test time, Dreamer trains two neural networks offline inside imagined RSSM rollouts. One network is the actor policy. The other is the value critic.

The critic $V_\psi$ learns to predict discounted long-term returns by bootstrapping across imagined trajectories. The actor updates its weights by differentiating imagined returns straight through the smooth latent dynamics. This method uses pathwise actor gradients.

Because training runs offline inside the latent model, live execution takes only one forward pass of the actor. Lab 06 (`lab06_horizon_myopia_dreamer`) records this exact compute drop.

Online CEM uses `45,000` rollout steps per tick. An amortized Dreamer policy uses `1` step per tick. That shift moves heavy computation out of the live control loop and into offline training.

## Compiled Policies Run Fast Live Yet Struggle When a Brand-New Goal Appears

Local lecture decks verify Dreamer's huge test-time speed gain over online CEM. They also note strong results across Atari and Minecraft in DreamerV3. Yet they mark a clear boundary where amortized policies fall short.

An actor network bakes one fixed reward function into its weights during offline training. If a user gives the robot a brand-new goal or adds a new safety rule at test time, the actor cannot adapt without retraining.

An online receding-horizon planner like CEM or MPPI simply swaps in the new cost function and replans right away. Choosing between online planning and imagined policy learning therefore trades live speed against test-time goal flexibility.
