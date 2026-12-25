---
title: "World Models for Robotics I: MPC, Sim-to-Real, and SuperMimic"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-17-world-models-for-robotics-i.txt"
sha256: "529bbbe3efb37a281df1a068327fe9409c98147d45c583a1474a072be1a2cc8c"
inspection_scope: "complete_source_read"
---

# World Models for Robotics I: MPC, Sim-to-Real, and SuperMimic

Sending a desired motion to a robot motor does not mean the limb reaches it. Heavy limbs lag behind commands, and feet slip when floor grip changes. Robotics world models manage this feedback-and-delay limit through online replanning or offline policy training.

## Why Can't a Walking Robot Replay a Pre-Planned Motion Script Open-Loop?

A physical robot obeys force balance, such as $m\dot{v} = F_{\text{hand}} + F_{\text{friction}}$, not a fixed script. Motors respond with measurable lag. Ground contact forces also switch abruptly whenever a foot lifts or slides.

One tiny tilt error grows larger on the very next millisecond. Running a long open-loop script lets those slips compound until the robot falls. In `lab05_kalman_belief_filter`, open-loop rollout error climbs to 3.3985 RMSE.

Live feedback cuts that drift sharply. Closed-loop Kalman belief filtering lowers position error to 0.2208 RMSE. That even beats raw noisy sensing at 0.4507 RMSE.

## Why Does Online MPC Replan After Executing Only One Tiny Slice?

Model Predictive Control (MPC) uses a dynamics model online to choose short-horizon commands. In MIT Cheetah 3 Convex MPC (pp. 27–35), the controller optimizes ground reaction forces. It enforces friction cones and swing-foot rules, then converts planned forces into joint torques.

Critically, the robot runs only the first brief slice of that plan. It immediately reads fresh proprioception (joint angles $q$, speeds $\dot{q}$), body tilt (IMU), and foot contact. It then solves a fresh plan. Tight measure-plan-execute-replan loops stop slips and lag from piling up.

## Why Does a Differentiable World Model Speed Up Offline Policy Training?

Online MPC solves an optimization problem inside every tick. That can run too slowly for full-body humanoids. An alternative trains a fast reflex policy offline in simulation and deploys only the proprioceptive actor.

Standard simulator reinforcement learning treats physics as a black box. It relies on noisy trial-and-error updates. SuperMimic (pp. 45–58) fits a fast GPU dynamics surrogate to simulator transitions, or uses residual dynamics $f_{\text{physics}} + \Delta_\omega$.

Holding dynamics weights fixed, SuperMimic passes analytic derivatives backward through imagined rollouts into the actor: $(\partial \hat{J}/\partial \hat{s})(\partial \hat{s}/\partial a)(\partial a/\partial \theta)$. On the Unitree G1 humanoid, slides 57–58 note a 64x imagined-step annotation relative to PPO-WM for comparable return. They also report high H100 throughput versus MuJoCo Warp. At deployment, the world model drops away completely.

## Why Do Real Robots Still Fail After Mastering a Simulator?

Two separate gaps divide imagined training from real hardware (pp. 59–65). First, model-fitting error separates the learned GPU surrogate from the simulator. Second, sim-to-real mismatch separates the simulator from real motor lag, joint wear, and floor friction.

A policy trained on one fixed simulator setting can exploit brittle quirks. Those quirks vanish on real metal and rubber. Real deployment therefore begins with system identification. Engineers measure hardware response and calibrate baseline mass, friction, and actuator delay.

## Why Does Domain Randomization Force a Policy to Read Live Sensor History?

Calibration alone never covers every floor surface, battery dip, or hardware wear shift. Domain randomization solves $\max_\theta \mathbb{E}_{\xi \sim p_{\text{train}}}[J(\theta; \xi)]$. It randomizes physical context $\xi$ (mass, friction, motor delay) across training rollouts.

One shared policy must stay upright without being told $\xi$. It therefore learns to infer hidden slip and lag from its own recent sensor history. On real hardware, those reflexes adjust immediately without stopping to recalibrate.

Probabilistic ensembles such as PETS (pp. 17–26) handle uncertainty from another angle. Instead of predicting one single next state, they track a spread of possible outcomes. That stops planners from exploiting one overconfident model mistake.

## Why Can Open-Loop Scripts Still Work in Stiff, Contact-Free Settings?

Feedback and randomization matter most when contact and lag drive instability. Suppose a stiff factory arm moves slowly in empty air with zero outside bumps. With no floor slip and no contact force switches, a pre-computed motion script needs very little live adjustment.

## A Concrete Worked Example

Suppose a delivery drone matches indoor flights closely in simulation. Outdoors, it drifts off course whenever it runs a 5-second planned motor script. Outdoor wind gusts and motor response lag separate predicted states from real flight.

Closing the loop fixes the drift. First, the team can run short-horizon MPC from live inertial readings after every brief step. Second, they can train a feedback policy across randomized wind gusts, payload weights, and calibrated motor delays. Even a perfect indoor simulator cannot replace live feedback outdoors.

## Plain-Word Glossary

- **Proprioception:** Live sensing of joint angles $q$, speeds $\dot{q}$, body tilt (IMU), and foot contact.
- **Model Predictive Control (MPC):** Planning short feasible commands online, running the first slice, measuring, and replanning.
- **Differentiable Dynamics Gradient:** Passing return derivatives backward through a fixed learned dynamics model into policy weights.
- **SuperMimic:** Training a Unitree G1 policy inside a GPU dynamics surrogate, then deploying only the actor.
- **System ID & Domain Randomization:** Calibrating baseline physics while training one policy across remaining parameter shifts.
- **Residual Dynamics ($f_{\text{physics}} + \Delta_\omega$):** Adding a learned correction on top of a baseline physics equation.

## What Would Prove This Explanation Wrong?

First, turn off sensor re-measurement in MIT Cheetah 3 MPC so it runs a full foot-force plan open-loop. Second, deploy a SuperMimic policy trained without delay or friction randomization onto a real Unitree G1 on a slippery floor. If both stay upright and track motions cleanly, this feedback-and-delay claim fails.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-17-world-models-for-robotics-i.txt`.
- **Spans:** Pages 5–15 (proprioception, contact force balance); pages 17–26 (learned, PETS, residual dynamics); pages 27–35 (MIT Cheetah 3 Convex MPC); pages 36–44 (differentiable policy gradients); pages 45–58 (SuperMimic, Unitree G1); pages 59–65 (system ID, domain randomization).
- **Labs:** `lab05_kalman_belief_filter` in `data/exports/lab-verification-results.json`.
- **Boundaries:** Slides 57–58 note the 64x figure compares imagined steps to comparable return, and the SONIC comparison uses different GPUs and data. It does not certify arbitrary unseen motions.
