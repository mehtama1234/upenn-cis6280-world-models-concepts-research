# upenn-cis6280-world-models-concepts-research — How Robots Learn Physics From Video Without Slowing Down Live Control

# Deep Survey: World-Action Models (WAMs), Sim-to-Real & Executable Code World Models

> **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
> - `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt` (66 slides)
> - `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt` (63 slides)
> - `raw-material/extracted/lecture-19-llms-as-world-models.txt` (52 slides)
> - `raw-material/resources/fetched/openvla.txt`, `dreamzero.txt`, `daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`

## 1. Embodied Robotics: Sim-to-Real & Surrogate Policy Learning (Lecture 17)
Physical robots operate under proprioceptive, IMU, tactile, and contact-dynamics constraints with strict closed-loop latency budgets:
- Classical receding-horizon MPC (e.g., MIT Cheetah 3 foot-force optimization) achieves high-rate stability when rigid-body equations are known.
- Learned neural dynamics and differentiable GPU surrogates (e.g., **SuperMimic** on Unitree G1, achieving a **64x** imagined-step comparison against PPO-WM) accelerate offline policy learning, while system identification and domain randomization narrow the sim-to-real transfer gap.

## 2. From VLAs to Real-Time World-Action Models (Lecture 18)
Vision-Language-Action policies (RT-2, OpenVLA, $\pi_0$, $\pi_{0.5}$, $\pi_{0.7}$, GR00T N1.5) train primarily on scarce teleoperated action logs. **World-Action Models (WAMs)**—including DreamZero, UWM, DreamDojo, DreamGen, VERA, Fast-WAM, and LingBot-VA—co-train future visual/spatial prediction alongside motor actions so abundant video data shapes physical representations.
- **The Training-vs-Deployment Latency Split:** Lecture 18 highlights **Fast-WAM** (`190 ms` direct action decoding vs. `810 ms` synchronous imagine-then-act) and **LingBot-VA** (asynchronous overlapped visual imagination and action execution) as essential for meeting real-time robot control clocks.

## 3. LLMs & Executable Code as World Models (Lecture 19)
Lecture 19 decomposes LLM world modeling across four roles: state inference, policy, transition prediction, and reward evaluation (SayCan, ReAct, ASPIRE, PEAR, RAP).
- Pure natural-language self-evaluation suffers from fluent proxy blind spots (and reward-hacking gaps in Language-to-Rewards / Eureka).
- **Executable Code World Models** (WorldCoder counterexample-driven Python program revision, CWM 32B execution-trace training, Code World Models for General Game Playing) ground transition prediction in deterministic interpreter checks that immediately surface counterexamples.

## 4. What Evidence Does Not Establish
Local lecture decks verify Fast-WAM latency splits (`190 ms` vs. `810 ms`) and executable code revision in structured/programmatic domains, but note that unified long-horizon contact planning in unstructured physical environments remains unsolved.

---

# How Robots Learn Physics From Video Without Slowing Down Live Control

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** watch, practice, delay, react, check

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a robot gain physical intuition from watching videos without becoming too slow to catch a slipping object live?

Robot action logs are scarce, while videos showing how objects move are abundant. Practicing future scene prediction alongside hand moves teaches a shared feel for physics. Yet stopping to imagine a full future movie before every live move creates a fatal delay. Decoupling practice from live reaction—or running fast checks in executable code—keeps reaction times sharp unless a novel obstacle demands multi-step lookahead.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** World-Action Models (DreamZero, UWM, Fast-WAM, LingBot-VA) co-train future visual/spatial prediction with robot action generation, then decouple or overlap visual imagination at test time (Fast-WAM 190 ms direct action vs. 810 ms imagine-then-act), while digital/agentic systems compile world beliefs into executable code revised on counterexamples (WorldCoder, CWM 32B).
2. **Why it helps:** Joint future-prediction training transfers physical dynamics from abundant video into the shared policy backbone, while direct or overlapped action decoding removes hundreds of milliseconds of synchronous video-rendering delay from the live control clock.
3. **Why that matters:** Closed-loop robotics hits a hard waiting_or_movement wall: waiting 810 ms for a full video rollout before issuing a joint command turns tiny contact slips into dropped objects or collisions.
4. **Simple picture:** Picture a tennis player who watches hours of match film during practice to read spin and bounce, then reacts on court in a split second without pausing mid-swing to replay a slow-motion movie in their head.
5. **What would disprove it:** If a Fast-WAM model that skips test-time video imagination drops to the exact same success rate as an action-only policy on unseen objects—or if 810 ms imagine-then-act beats 190 ms direct control on dynamic moving catches—then decoupling training-time world modeling from test-time reaction fails.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A carpenter who builds spatial intuition through years of measuring and cutting, then adjusts a saw stroke in milliseconds by feel without drafting a new blueprint mid-cut.
- **Where the analogy breaks:** A human seamlessly switches between fast reflex and deliberate mental simulation, whereas current WAM architectures must explicitly choose direct decoding (Fast-WAM) or asynchronous overlapped paths (LingBot-VA).
- **Boundary / counterexample:** Direct fast reaction without test-time lookahead struggles on novel multi-step obstacle puzzles, and executable code world models only apply cleanly where environment rules can be formalized.
- **Transfer puzzle:** A warehouse grasping team upgrades from a fast reactive policy to a joint video-and-action model. Offline scores rise, yet on the moving conveyor belt the gripper misses packages because control lag jumped from 190 ms to 810 ms. *How can the team keep the physical understanding gained from future-prediction training without paying the 810 ms live lag?*
  - *Strong answer:* Explains the training-vs-deployment latency split: keep joint future-prediction training so the shared backbone retains physical dynamics, then switch inference to direct action decoding (Fast-WAM) or asynchronous overlapped execution (LingBot-VA) to restore sub-200 ms control.
  - *Common misconception:* Assumes the team must either abandon world-model training completely or keep synchronous imagine-then-act on every tick.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **World-Action Model (WAM) & Fast-WAM** (Co-training future scene prediction with actions during practice, then reacting directly at 190 ms live), **Overlapped Execution (LingBot-VA)** (Running future imagination in the background so live robot moves never stall), **Executable Code World Model (WorldCoder / CWM)** (Testing environment rules in runnable code so real counterexamples expose exact bugs)
- **Source:** `research/deep-surveys/world-action-models-and-executable-code-wms.md` (SHA-256: `e43ce31377af05a1…`)
- **What proof does not establish:** Grounded in CIS 6280 Lectures 17–19 (SuperMimic 64x imagined steps, Fast-WAM 190 ms vs. 810 ms, WorldCoder/CWM); does not establish how to unify millisecond reflex control with long-horizon contact planning.
