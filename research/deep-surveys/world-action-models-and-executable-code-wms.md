---
title: "Waiting for a Full Video Frame to Render Makes a Robot Slip Before It Can React"
slug: "world-action-models-and-executable-code-wms"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Waiting for a Full Video Frame to Render Makes a Robot Slip Before It Can React

A robot arm or humanoid cannot pause for one second between motor commands without losing balance. Yet gathering real robot teleoperation data is slow and costly. This survey traces Lectures 17, 18, and 19 across surrogate simulators, fast World-Action Models, and executable code world models.

Verified local sources:
- `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt`
- `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt`
- `raw-material/extracted/lecture-19-llms-as-world-models.txt`
- `raw-material/resources/fetched/openvla.txt`
- `raw-material/resources/fetched/dreamzero.txt`
- `raw-material/resources/fetched/daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`
- `data/exports/lab-verification-results.json` (`lab04_wam_latency_sim2real`)

## Physical Robots Operate Under Strict Control Clocks Where Delayed Commands Cause Loss of Balance

Lecture 17 examines how real robots act under joint encoders, inertial sensors, and tactile contact. All of these signals run inside tight control clocks. When rigid-body equations are known well, classical receding-horizon Model Predictive Control runs at high rates.

For example, MIT Cheetah 3 optimizes foot forces directly inside a fast control loop. When dynamics are hard to write down or contact switches abruptly, training straight on hardware is too slow and risks damage.

Offline simulators and differentiable GPU surrogate models speed up policy training sharply. On the Unitree G1 humanoid, SuperMimic reaches a `64x` imagined-step comparison against proximal-policy world models.

System identification and domain randomization narrow the simulation-to-reality gap. Even then, real hardware keeps discontinuous contact modes, actuator compliance, and `50` to `100 ms` loop delay. Those limits come from physical movement speed and delayed feedback.

## Pure Robot-Action Policies Run Out of Teleoperation Data Whenever Surfaces or Objects Shift

Lecture 18 compares Vision-Language-Action policies, or VLAs, against World-Action Models, or WAMs. VLAs include RT-2, OpenVLA, $\pi_0$, $\pi_{0.5}$, $\pi_{0.7}$, and GR00T N1.5. They map camera frames and text directly to motor actions.

VLAs run quickly at test time, typically under `200 ms`. They perform well inside their training demonstrations. Their main limit is sample support.

VLAs train mostly on teleoperated robot action logs. Gathering those logs requires human operators and physical robots.

Because teleoperation sets are tiny next to internet video, pure VLAs struggle under physical shifts. When surface friction, lighting, or object shapes change outside recorded demonstrations, action accuracy drops.

## Co-Training Future Video With Motor Actions Transfers Physical Dynamics From Abundant Video

World-Action Models include DreamZero, UWM, DreamDojo, DreamGen, VERA, Fast-WAM, and LingBot-VA. They change the training objective. Instead of learning only an action head from scarce robot logs, they co-train future visual or spatial prediction alongside motor actions.

Abundant unlabeled video data shapes the shared internal representation of how objects fall, slide, and collide. Scarce robot teleoperation data then only needs to link that physical representation to motor commands.

This directly relieves the sample-support limit without needing millions of new teleoperated robot hours. A direct disproof test trains two identical networks on the same robot logs.

One network uses video co-training and the other does not. Both are then tested under shifted friction or novel objects. If video co-training did not improve generalization, WAMs would add no gain over plain VLAs.

## Pausing to Render Full Video Frames Injects Fatal Dead Time Into Live Robot Control

Co-training on video gives a WAM strong physical knowledge. However, running full video generation inside the live control loop creates a severe waiting limit.

Lecture 18 reports that a synchronous imagine-then-act WAM takes `810 ms` per action decision. While the GPU spends `810 ms` rendering future frames, the real robot keeps moving under stale commands.

Lab 04 (`lab04_wam_latency_sim2real`) measures this waiting failure under a `0.45x` surface friction shift. A nominal VLA with no imagination delay holds a tracking cost of `0.1452`.

Adding `3` control ticks of synchronous `810 ms` imagination delay pushes the slow WAM tracking cost up to `2.062`. That cost is more than fourteen times worse than the plain VLA.

Even an accurate physical model fails closed-loop control when its command arrives too late. Waiting time, not prediction quality alone, governs live robot stability.

## Learning Physics From Video Offline While Decoding Actions Directly Keeps Hardware Responsive

Lecture 18 highlights two designs that keep video-pretrained physics while meeting real-time clocks. Fast-WAM co-trains future video prediction during training. At test time, it skips synchronous video rendering and decodes actions directly.

That split cuts live latency from `810 ms` down to `190 ms`. LingBot-VA takes a parallel route by overlapping visual imagination and motor execution asynchronously.

In Lab 04 (`lab04_wam_latency_sim2real`), the fast `190 ms` direct-decoding WAM reaches a tracking cost of `0.0162` under the `0.45x` friction shift. It beats both the nominal VLA at `0.1452` and the slow `810 ms` WAM at `2.062`.

The trade-off stays clear. Direct fast decoding works well for reactive tracking. Yet it can struggle on brand-new multi-step obstacle puzzles that truly require lookahead.

## Language Models Hallucinate Physical Outcomes When Left to Judge Their Own Imagined Steps

Lecture 19 studies large language models acting as world models across four roles. Those roles are state inference, policy selection, transition prediction, and reward evaluation.

Systems such as SayCan, ReAct, ASPIRE, PEAR, and RAP use text reasoning to plan step by step. When a language model grades its own text rollouts without an external check, it hits a clear proxy gap.

Fluent natural-language prose can sound convincing while breaking basic state rules or physics. In reward design systems such as Language-to-Rewards and Eureka, an optimizer can also exploit loose text-written reward formulas.

The policy earns high proxy reward without finishing the real task. A simple check compares self-graded text rollouts against real environment execution to reveal hidden state errors.

## Executable Code World Models Ground State Transitions in a Real Interpreter Instead of Guessing

Executable code world models fix unchecked text reasoning by replacing prose guesses with runnable programs. WorldCoder writes a Python transition simulator. Whenever real environment feedback exposes a counterexample, WorldCoder edits the program.

Code World Models for General Game Playing and CWM 32B follow a related path. CWM 32B trains on step-by-step execution traces so state updates stay tied to deterministic code runs.

Running a Python interpreter surfaces syntax bugs, broken invariants, and counterexamples right away instead of hiding them in smooth prose.

Local lecture decks verify Fast-WAM's `190 ms` versus `810 ms` latency split and code repair in structured domains. They also note that unified long-horizon contact planning in unstructured physical rooms stays open. Soft real-world contact cannot yet be written as a short Python rule.
