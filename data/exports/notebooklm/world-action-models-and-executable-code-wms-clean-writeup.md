---
title: "How Robots Learn Physics From Video Without Slowing Down Live Control"
topic: "world-action-models-and-executable-code-wms"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How Robots Learn Physics From Video Without Slowing Down Live Control

Teleoperated robot action logs are expensive and scarce.
Videos showing how objects slide, roll, and collide are abundant.
World-Action Models (WAMs) co-train future visual prediction with motor actions to learn physics from video.

## Why do pure action policies struggle on new physical objects?

Vision-Language-Action models such as RT-2, OpenVLA, pi_0, and GR00T N1.5 train mainly on robot logs.
Small robot datasets cause action-only policies to memorize specific objects and surface conditions.
When a new object slips or friction drops, the policy lacks physical dynamics knowledge.

Co-training a shared backbone to predict future frames alongside actions fixes this data shortage.
DreamZero, UWM, DreamDojo, and Fast-WAM absorb motion physics from abundant video during training.

## Why does imagining a full video before moving break live control?

Physical robots run on strict real-time control clocks.
Pausing to render a full future video before each joint command adds fatal latency.
In Lecture 18, synchronous imagine-then-act execution takes 810 milliseconds per step.

During an 810-millisecond stall, a slipping package drops or a balanced object tips over.
Our deterministic lab tested this delay under a 0.45x friction shift.
A nominal action-only VLA scored 0.1452 tracking cost.
A slow 810 ms imagine-then-act WAM degraded to 2.062 tracking cost.

## Why does decoupling training-time imagination from test-time decoding fix the lag?

Fast-WAM separates training from live execution.
During training, joint future-prediction loss embeds physical dynamics into the shared backbone weights.
At test time, Fast-WAM skips synchronous video rendering and decodes actions directly in 190 milliseconds.

LingBot-VA takes a complementary path by running visual imagination asynchronously alongside live execution.
In our lab test under the 0.45x friction shift, Fast-WAM's 190 ms direct control cut tracking cost to 0.0162.
That beat both the nominal VLA (0.1452) and the slow 810 ms WAM (2.062).

## Why do software agents use executable code as a world model?

In programmatic domains, natural-language LLMs often hallucinate transition rules and pass fluent self-checks.
Executable code world models such as WorldCoder and CWM 32B replace text guesses with runnable code.
Whenever real feedback contradicts the program, the interpreter exposes an exact counterexample for revision.

## Why does fast direct decoding still hit limits?

Direct 190 ms decoding reacts cleanly on familiar contact physics, yet lacks lookahead for novel obstacle puzzles.
Executable code models also require domains where rules can be formalized cleanly.

One direct experiment can disprove this explanation.
Compare Fast-WAM without test-time video rendering against an action-only policy on unseen objects.
If success rates match, or if 810 ms imagine-then-act beats 190 ms control on moving catches, decoupling fails.
