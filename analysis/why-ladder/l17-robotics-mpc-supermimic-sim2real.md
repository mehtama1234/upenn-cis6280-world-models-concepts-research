# World Models for Robotics I: MPC, Sim-to-Real, and SuperMimic

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l17-robotics-mpc-supermimic-sim2real`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt`
- **SHA-256:** `529bbbe3efb37a281df1a068327fe9409c98147d45c583a1474a072be1a2cc8c`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Rather than treating a desired reference motion as a motor command or relying solely on slow, non-differentiable black-box RL in a simulator, robotics world models predict how physical state evolves under feasible commands in two distinct ways: online receding-horizon MPC (such as MIT Cheetah 3 choosing foot forces and replanning from fresh measurements) and offline differentiable surrogate training (such as SuperMimic fitting a GPU dynamics model to simulator transitions, backpropagating return gradients through predicted states to train a proprioceptive policy, and bridging sim-to-real via system identification and domain randomization).
2. **Why it helps:** Executing only the first short interval of an MPC plan and immediately re-measuring the robot's actual tilt, joint angles, and contact state prevents small model errors and unexpected slips from compounding over a horizon. For policy learning, fitting a differentiable GPU world model to simulator transitions lets the actor receive direct analytic sensitivities of predicted motion with respect to its commands instead of noisy score-function estimates, while calibrating baseline physics and randomizing mass, friction, and actuator delay forces one shared policy to handle hidden hardware variations from sensor history alone.
3. **Why that matters (`feedback_or_delay` limit):** A physical robot's actuators lag behind commanded setpoints, contact forces flip discontinuously when a foot lifts or slides, and both model-fitting error and sim-to-real mismatch separate predicted motion from real hardware. Without tight sensor feedback loops, receding-horizon replanning, and training across actuator delays and contact variations, any open-loop command sequence drifts into instability or falls.
4. **Simple picture:** Imagine balancing a broomstick upright on your open palm while walking across a room that might have a slippery patch. You cannot plan every wrist twitch in advance and close your eyes because your hand lags slightly and the floor might shift. Either you look at the broom every split second and pick a new tiny push (online planning), or you practice on brooms of slightly different weights and slickness until your reflexes react instantly to what your hand feels (a trained policy).
5. **Disproof test:** Turn off sensor re-measurement in MIT Cheetah 3 MPC so the robot executes an entire planned foot-force sequence open-loop, or deploy a SuperMimic policy trained without actuator delay and friction randomization onto a real Unitree G1 on a slippery surface. If the robot stays balanced and tracks reference motions without feedback corrections or delay/friction tolerance, then the feedback-and-delay constraint claimed here is wrong.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `command`, `delay`, `slip`, `sense`, `adjust`
- **Question & purpose:** Why can't a robot just replay a recorded dance or walking plan like a video, without constantly checking its own body and adjusting?
- **Plain answer:** Sending a command to a robot joint is not the same as reaching that position. Heavy limbs and motors always respond with a small delay, and a foot can slip the moment it touches the floor. Because of that, a robot cannot plan a long move once and walk blind. One way to stay upright is to predict a few steps ahead, carry out only the very first tiny command, sense where the body really ended up, and adjust the plan right away. Another way is to practice in a fast pretend world across many weights, floor grips, and motor delays. That practice builds a fast reflex rule that reads live body signals and knows how to adjust on the real robot.
- **Answer-changing condition:** If a robot arm moves slowly in empty air with stiff gears, no outside bumps, and no floor or object contact, a pre-computed motion script can work with very little adjustment.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Driving a car on a windy highway with slightly worn tires requires nudging the steering wheel every moment based on what you see and feel, rather than locking the wheel to a pre-drawn map before leaving the driveway.
- **What the analogy does NOT preserve:** A human driver already has a built-in feel for steering and does not separate offline simulator training from online force optimization, whereas robotics systems explicitly choose between online trajectory optimization (MPC) and offline differentiable policy training with domain randomization.
- **Unfamiliar transfer puzzle:** An engineering team builds a drone that delivers packages in gusty outdoor wind; their simulation matches indoor flights closely, yet the drone drifts off course whenever it runs a full five-second planned motor script outdoors.
- **Same mechanism:** Just like a walking robot facing actuator lag and floor slip, the drone faces wind disturbances and motor response delay that separate predicted states from real hardware. Short-horizon replanning from live inertial readings, paired with calibrating motor lag and randomizing wind and payload mass during policy training, addresses the same feedback-and-delay limit.

### Transfer Rubric

- **Strong:** Explains that executing a five-second script open-loop lets wind and motor delay compound, and recommends either short-horizon replanning from live inertial measurements or training a feedback policy across randomized payload mass, wind gusts, and motor delays.
- **Partial:** Suggests making the indoor physics simulator more detailed, without noting that open-loop five-second execution will still drift under unmeasured outdoor gusts and actuator delay.
- **Misconception:** Claims that once the drone's indoor simulator error reaches zero, a five-second pre-planned motor script will fly accurately outdoors without live sensor feedback.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Proprioception and State Estimation** | Measuring a robot's own joint angles, joint speeds, body tilt, and foot contact over time to estimate what the body is actually doing right now. |
| **Model Predictive Control (MPC)** | Using a predictive model online to pick the best short sequence of feasible commands, executing only the first brief slice, measuring the real result, and replanning. |
| **Differentiable World-Model Policy Gradient (dJ_hat/ds_hat * ds_hat/da * da/dtheta)** | Passing math derivatives backward through a fixed learned dynamics model so the policy learns directly how tweaking a command changes predicted future motion and return. |
| **SuperMimic** | A humanoid motion-tracking framework that fits a fast GPU dynamics surrogate to simulator transitions, trains a reusable policy through imagined rollouts, and deploys only the proprioceptive actor on the real Unitree G1. |
| **System Identification and Domain Randomization** | Calibrating simulator mass, friction, and actuator delay to real hardware measurements while training one shared policy across a range of remaining physical variations. |
| **Residual Dynamics Model (f_physics + Delta_omega)** | Predicting the next state by adding a learned correction term on top of a baseline physics equation. |

### Evidence Boundaries

- **Boundaries:** The lecture notes explicitly on slides 57-58 that the 64x annotation compares imagined steps to comparable return and that the SONIC compute comparison uses different GPU hardware and training data, so it does not establish performance on arbitrary unseen motions.
- **Verification script:** `none`
- **Source spans:**
  - Pages 5-15: Closed-loop robot interface, proprioception (q, q_dot), IMU, tactile sensing, contact-aided state estimation, forward kinematics vs. dynamics, action interfaces, and contact force balance m v_dot = F_hand + F_friction.
  - Pages 17-26: Learning dynamics (one-step weighted loss, multi-step rollouts, probabilistic PETS distribution, teacher forcing vs. Self Forcing / DMD, physics vs. learned vs. residual models).
  - Pages 27-35: MIT Cheetah 3 Convex MPC (foot-force optimization, friction and swing-foot constraints, leg-controller torque conversion, receding-horizon measure-plan-execute-replan loop) and PointWorld comparison.
  - Pages 36-44: World models for policy learning (imagined rollouts, value critic V_psi, score-function vs. differentiable dynamics gradients, and world model present in training but absent at deployment).
  - Pages 45-58: SuperMimic on Unitree G1 (simulator data collection with physical context xi, GPU surrogate fitting, actor gradient through learned dynamics, 64x imagined-step annotation vs. PPO-WM, and H100 throughput vs. MuJoCo Warp).
  - Pages 59-65: Two gaps (model fitting error vs. sim-to-real mismatch), system identification, domain randomization max_theta E_{xi~p_train}[J(theta; xi)], and closed-loop hardware evaluation.
