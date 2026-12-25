---
id: "course_concept:cis6280-l01-world-models-overview"
title: "World Models: Learning an Internal Simulator to Act and Reason"
source: "raw-material/extracted/lecture-01-world-models-overview.txt"
sha256: "6dfaecd7ec96dd1a2408e7d245c205f9ef96b026ac6bcbeb580b490a7a0e372e"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# World Models: Learning an Internal Simulator to Act and Reason

A world model is an internal simulator inside an agent. It keeps a working picture of the current world. It also predicts how the world changes after a chosen move. Instead of reacting blindly to the current camera view, the agent tests moves internally first.

## Why Can Pure Reflexes Fail in the Physical World?

In the 1980s, Rodney Brooks built simple robots with no internal map. They followed a fast reflex loop. They looked, reacted at once, and looked again. That reflex loop works when mistakes are cheap and feedback arrives right away.

Physical tasks break that condition when damage happens before feedback returns. Suppose a robot reaches for a cup behind a tall block tower. If the arm moves straight ahead, it hits the tower. The blocks fall over before the robot feels the bump.

That crash exposes a root limit: delayed and irreversible feedback. Once the tower falls, feedback comes too late for the current try. Digital coding agents such as OpenAI Codex run fast tests and undo edits cleanly. Physical robots such as V-JEPA 2 face blocked views, real contact, delay, and breakage.

## Why Separate Predicting Consequences from Choosing Actions?

A reactive reflex ties one scene directly to one fixed move. If the goal changes, that fixed reflex breaks. If a new obstacle appears, the reflex fails again. The agent must relearn a brand-new response for every scene and goal pair.

A world model splits this job in two. First, it predicts the consequence of each candidate move. Second, a planner uses those predictions to pick the best move.

This split lets the agent reuse cause-and-effect knowledge across new goals. Suppose the user now asks the robot to push the blocks instead of grabbing the cup. The physical rules stay the same. Only the action choice changes.

## Why Must an Internal Representation Drop Some Details and Keep History?

A representation is a compact summary carried forward from camera views and past moves. Raw camera frames hold millions of pixel numbers. Most of those numbers do not affect what happens next. For a block tower, paint color does not decide whether it falls. Which block supports which other block decides everything.

A single still photo also hides motion. From one frame alone, you cannot tell which way a ball rolls. Keeping a summary of past frames and past commands fills in that hidden motion.

Yann LeCun shows this with a falling bottle. Nobody can predict every air swirl or tiny vibration around the bottle. You only need an abstract summary that predicts whether the bottle tips, rolls, or breaks.

## Why Does Action-Conditioned Prediction Matter More Than Passive Video?

Passive prediction only guesses what happens if nobody touches the scene. Action-conditioned prediction asks what happens if the agent takes a specific move. That shift turns a passive observer into a decision maker.

Five foundational ideas from the field point to this link:

- Ilya Sutskever ties strong prediction to deep compression of hidden causes.
- Jitendra Malik notes that web text lacks physical contact experience.
- Richard Sutton argues that agents learn by predicting action consequences.
- Fei-Fei Li emphasizes three-dimensional spatial structure.
- Yann LeCun argues for abstract prediction over raw pixel copying.

Modern systems apply this idea across six major domains:

- Genie 3 builds interactive video worlds that respond to user actions.
- Marble creates persistent three-dimensional worlds that users can edit.
- GAIA-4 simulates driving counterfactuals under different steering moves.
- GraphCast forecasts 10-day global weather in under one minute.
- AIDO Cell 1.0 predicts how a virtual cell reacts to perturbations.
- DayDreamer lets real robots practice moves inside imagined trials.

## Why Do Multi-Step Imagined Rollouts Drift Over Time?

A rollout is a multi-step imagined sequence. The model predicts step one from the current state. It then feeds that predicted step back in to predict step two. This loop repeats across a chosen horizon.

Because each step builds on the previous guess, small errors pile up. Ha and Schmidhuber showed in 2018 that early errors grow into distorted futures. Longer horizons give earlier warning of distant traps. They also give prediction errors more steps to compound.

## Why Must an Agent Still Close the Loop with Real Observations?

No internal simulator is exact. Hidden friction, bumped objects, or blocked views always create surprises. Closed-loop interaction fixes this by pairing imagination with fresh real evidence.

The agent predicts consequences, executes a move, and observes what actually happened. It then updates its internal state before choosing the next move. Within one episode, real readings fix the current belief. Across many episodes, those surprises train a better predictor.

## A Concrete Worked Example

Picture a robot arm facing a mug behind three stacked wooden blocks. A reflex trained on empty tables reaches straight ahead and knocks the stack down.

A world-model agent first builds a summary of block positions and support from recent views. It rolls out two candidate paths internally. Path one moves straight forward and predicts contact followed by collapse. Path two curves around the side and predicts clear space around the mug. The agent picks path two, moves partway, checks the camera for clearance, and grasps the mug cleanly.

## What Would Prove This Explanation Wrong?

Place an agent in new arrangements of familiar objects where the goal changes on every trial. Make mistakes irreversible so fallen objects stay fallen. Give a purely reactive controller no consequence predictor and no extra practice trials. If that reactive controller matches the world-model agent on first-attempt success, this explanation fails.

When the task never changes, feedback is instant, and mistakes undo for free, fast reflexes already suffice.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-01-world-models-overview.txt` (pages 8–52, complete read).
- Key sections: digital versus physical agents (pages 8–9), five hypotheses (pages 10–15), reactive boundary and cup-and-tower failure (pages 17–24), three threads (pages 25–45), and six domains (pages 47–52).
- Boundary: this overview sets up the core concepts and threads. Probabilistic equations, contact physics, and Bayesian filtering appear in later lectures.
