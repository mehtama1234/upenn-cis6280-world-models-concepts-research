# Why Synchronous Visual Imagination Breaks Robot Control Clocks and How Fast-WAM Decouples It

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt` (66 slides)
  - `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt` (63 slides)
  - `raw-material/extracted/lecture-19-llms-as-world-models.txt` (52 slides)
  - `raw-material/resources/fetched/openvla.txt`, `dreamzero.txt`, `daydreamer-world-models-for-physical-robot-learning-wu-et-al.txt`

**Why does waiting for a world-action model to imagine future video frames before moving make a physical robot unstable, and how can future prediction shape motor representations without slowing down the control loop?**

## 1. Embodied Robotics: Sim-to-Real and Surrogate Policy Learning (Lecture 17)
Physical robots operate under proprioceptive, IMU, tactile, and contact-dynamics constraints with strict closed-loop latency budgets:
- Classical receding-horizon MPC (such as MIT Cheetah 3 foot-force optimization) achieves high-rate stability when rigid-body equations are known.
- Learned neural dynamics and differentiable GPU surrogates (such as **SuperMimic** on Unitree G1, achieving a **64x** imagined-step comparison against PPO-WM) speed up offline policy learning, while system identification and domain randomization narrow the sim-to-real transfer gap.

## 2. From VLAs to Real-Time World-Action Models (Lecture 18)
Vision-Language-Action policies (RT-2, OpenVLA, $\pi_0$, $\pi_{0.5}$, $\pi_{0.7}$, GR00T N1.5) train primarily on scarce teleoperated action logs. **World-Action Models (WAMs)**—including DreamZero, UWM, DreamDojo, DreamGen, VERA, Fast-WAM, and LingBot-VA—co-train future visual/spatial prediction alongside motor actions so abundant video data shapes physical representations.
- **The Training-vs-Deployment Latency Split:** Lecture 18 highlights **Fast-WAM** (`190 ms` direct action decoding vs. `810 ms` synchronous imagine-then-act) and **LingBot-VA** (asynchronous overlapped visual imagination and action execution) as essential for meeting real-time robot control clocks. In `lab04_wam_latency_sim2real`, adding 3 control ticks of synchronous imagination delay (`810 ms`) degrades tracking cost to `2.062`, whereas decoupling test-time direct decoding (`190 ms` Fast-WAM) keeps cost at `0.0162` under a `0.45x` friction shift (compared to `0.1452` for a nominal VLA).

## 3. LLMs and Executable Code as World Models (Lecture 19)
Lecture 19 decomposes language-model world modeling across four roles: state inference, policy, transition prediction, and reward evaluation (SayCan, ReAct, ASPIRE, PEAR, RAP).
- Pure natural-language self-evaluation suffers from fluent proxy blind spots (and reward-hacking gaps in Language-to-Rewards / Eureka).
- **Executable Code World Models** (WorldCoder counterexample-driven Python program revision, CWM 32B execution-trace training, Code World Models for General Game Playing) ground transition prediction in deterministic interpreter checks that immediately surface counterexamples.

## 4. What Evidence Does Not Establish
Local lecture decks verify Fast-WAM latency splits (`190 ms` vs. `810 ms`) and executable code revision in structured/programmatic domains, but note that unified long-horizon contact planning in unstructured physical environments remains unsolved.
