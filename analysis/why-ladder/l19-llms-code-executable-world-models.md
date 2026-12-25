---
title: "LLMs and Code as Executable World Models"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-19-llms-as-world-models.txt"
sha256: "c556d27b8417f240944ada7d7b3ecbe824454a8003a8dbd9d467ad9bb58a272f"
inspection_scope: "complete_source_read"
---

# LLMs and Code as Executable World Models

A language model can narrate a smooth future story and grade its own plan. Yet prose omits physical details, and self-grading shares every blind spot in the guess. Turning imagined rules into runnable code checked against real outcomes directly confronts this proxy gap.

## Why Does Narrating Future States in Text Hide Crucial Physical Details?

One language model can play four distinct roles via its prompt (pp. 4–15). It can infer state, act as a policy, predict transitions, or evaluate plans. Probing studies (Li et al.; Gurnee and Tegmark) show models encode spatial clues. Still, static probes do not prove accurate transition rules.

Plain text compresses rich physical geometry into coarse words. Saying "place the red block beside the blue block" hides exact gaps, finger grip, friction, and balance. When a model chains its own text guesses forward (as in RAP on Blocksworld), omitted details quietly break physical consistency.

## Why Does Letting a Language Model Grade Its Own Plan Create a Proxy Gap?

Suppose a language model predicts that a robot hand lifts a cube. Now suppose the same model checks whether that plan succeeded (slide 48). Because both steps share the same false belief about grip, the self-check passes an impossible plan.

A matching proxy gap hits language-to-reward code (Language to Rewards, Eureka). Slide 49 gives a clear teaching illustration. A reward scoring hand height while forgetting object support lets a policy raise an empty hand to maximum score. External execution checks are required to catch what self-grading hides.

## Why Does Training on Real Execution Traces Beat Static Code Text?

Static source code only shows how programs are written. It does not show how variables and memory evolve at run time. Code World Model (CWM, pp. 28–34) trains a 32B language model on real Python execution traces and Docker interaction logs.

Training minimizes next-observation loss $-\log p(o_{t+1} \mid h_t, a_t)$ over real runtime outcomes. That grounds token prediction in verifiable state changes. Interactive agent loops (SayCan, ReAct, Agentic RL, DeepSeek-R1, ASPIRE, PEAR/RoboDojo) also pair reasoning with real environment feedback instead of trusting closed-book text chains.

## Why Is Writing a `step(state, action)` Simulator Different From Writing Policy Code?

Early coding agents (Code as Policies, ASPIRE) write policy code `choose_action`. That code picks which command to run next. Executable world models such as WorldCoder (pp. 35–45) instead write transition code `step(state, action)`.

That separation brings two concrete gains. First, a classical search algorithm can query the Python simulator thousands of times. It never needs to call the slow language model on every branch.

Second, real tests keep the code honest. Whenever a real environment outcome contradicts the program (such as hidden Sokoban teleporters), the model revises the code. Revision continues until every past counterexample passes cleanly.

## Why Do Hybrid Systems Split a Code Brain From a Video Renderer?

Executable code tracks exact object counts, persistent inventory, and strict logic (Code World Models for General Game Playing, Code as Worlds). Raw Python code alone cannot easily paint soft shadows, lighting, or camera textures.

Hybrid systems (GPT4Motion, Coding Agent as World Brain, Mundo) keep persistent state and rules inside an executable simulator or code brain. A video model then renders pixels conditioned on those explicit constraints.

Even then, slide 50 notes a strict time-scale wall. Slow language reasoning runs in seconds, while physical balance runs in milliseconds. Code world models still leave out continuous friction or contact details that the code interface does not expose.

## Why Can Plain Text Reasoning Still Work on Simple Symbolic Tasks?

Executable simulators add engineering overhead. If a task stays purely inside short text with simple fixed rules and zero hidden physics, talking through steps in words can work. The proxy gap opens wide whenever hidden geometry, contact, or external constraints decide real success.

## A Concrete Worked Example

Suppose a logistics team asks a language model to write warehouse routing rules. The same model simulates a week of orders in prose and grades its own plan. It awards itself an A+, yet real trucks miss half their delivery windows.

Both the prose story and self-grade omitted loading-dock queues and travel delays. Turning the routing logic into an executable Python simulator fixes that gap. Testing the code against real dispatch logs and revising rules on every mismatch grounds the plan in reality.

Asking a larger model to write longer prose before grading itself will not remove shared blind spots. External execution tests are what force rules to match real operations.

## Plain-Word Glossary

- **RAP vs ReAct:** Chaining predicted text states (RAP) versus running actions and reading real feedback (ReAct).
- **Code World Model (CWM):** A 32B model trained on real Python execution traces and Docker feedback.
- **WorldCoder:** Synthesizing explicit `step(state, action)` Python rules and revising them against counterexamples.
- **Policy Code vs World-Model Code:** Writing `choose_action` commands versus writing `step` transition rules.
- **Proxy World + Video Renderer:** Keeping persistent state in code (GPT4Motion, Mundo) while a video model draws pixels.
- **Language-to-Reward Proxy Gap:** Incomplete reward code that passes internal checks while missing the real goal.

## What Would Prove This Explanation Wrong?

Run an LLM on multi-step tasks (Sokoban with teleporters, Blocksworld, and robot reward synthesis) using only internal text rollouts and self-evaluation. Allow zero runnable transition code and zero external checks. If its self-graded plans match real outcomes and avoid reward-hacking as well as WorldCoder, this proxy-gap claim fails.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-19-llms-as-world-models.txt`.
- **Spans:** Pages 4–15 (four LLM roles, spatial probes, Code as Policies, Eureka); pages 16–27 (DeepSeek-R1, SayCan, ReAct, Agentic RL, ASPIRE, PEAR/RoboDojo); pages 28–34 (RAP, 32B CWM); pages 35–45 (WorldCoder, General Game Playing, GPT4Motion, Mundo); pages 46–52 (reliability limits, time scales, PhySimCode).
- **Boundaries:** Slides 48–49 are teaching illustrations (slide 49 illustrates reward-design failure rather than a reported Eureka run). The lecture gives architectural principles rather than quantitative leaderboards.
