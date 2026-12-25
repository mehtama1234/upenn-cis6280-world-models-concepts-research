---
id: "course_concept:cis6280-l03-environments-simulators-rollouts"
title: "Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap"
source: "raw-material/extracted/lecture-03-environments-simulators-rollouts.txt"
sha256: "3dad7706e803d256f27cf219c9a5bda53e7ea1a5c17f84e7bc5df8ae95b080e0"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap

A physics simulator runs motion equations on a computer. It lets an agent test thousands of moves safely without breaking hardware. Inside the engine, one robot command triggers a strict sequence of substeps, collision checks, and impulse updates. Tracing those steps explains why policies trained in clean simulation still fail in reality.

## Why Separate the Environment Interface from the Physics Engine?

A benchmark such as PushT splits its software into two clean parts. The environment interface, such as Gymnasium's `reset` and `step`, sets the contract. It defines what actions go in and what observations and rewards come out.

The transition engine, such as Pymunk, actually advances the hidden physical state `s_t`. Keeping these parts separate lets engineers change rewards or visuals without touching physics math. It also separates true physical state `s_t` from pixel observation `o_t`.

Executable simulators give four powers that real hardware lacks:

- Reset: return to the exact same starting state at zero cost.
- Branch: test several different moves from one identical moment.
- Repeat: replay a rollout bit for bit to debug failures.
- Parallelize: run thousands of simulated worlds at once.

## Why Break One Robot Action into Many Tiny Physics Substeps?

In PushT, the policy acts at 10 Hz, sending one command every 100 milliseconds. Jumping a full 100 milliseconds at once would break collision math. Fast objects would pass straight through walls before any contact check ran.

To stop tunneling, the simulator runs two clocks. Each 100-millisecond control step splits into `K = 10` physics substeps of `dt = 10` milliseconds each. First, the action becomes a target point `p* = p_t + 100 a_t`. Next, a PD controller computes acceleration `a_cmd = k_p(p* - p) - k_d v` to pull the pusher toward `p*`.

On every substep, the engine uses semi-implicit Euler integration. It updates velocity first, then moves position with that new velocity. That update stays more stable than forward Euler and changes the exact substep of first contact.

## Why Do Sharp Contact Boundaries Make Simulation Fragile?

Collision checks run in two stages on every substep. Broad-phase checks bounding boxes to skip distant shapes quickly. Narrow-phase geometry finds exact contact points `c`, surface normals `n`, and tangents `t`.

When two shapes approach with closing speed `v_n = v_rel . n`, the solver applies a brief contact impulse `J`. That instantaneous push shifts straight-line speed by `J / m`. When contact hits off-center with lever arm `r`, it also adds spin `Delta omega = (r x J) / I`.

Friction obeys Coulomb's law `|j_t| <= mu j_n`. Pymunk runs `space.iterations = 10` solver passes to settle multiple contacts together. Here we hit a root boundary constraint. Contact switches sharply between separating, sliding, and sticking. A tiny shift in angle or step size flips the active mode and makes trajectories jump.

Three-dimensional engines such as MuJoCo or Genesis extend this same structure. They track 3D pose with rotation matrices or quaternions, joint angles `q`, forward kinematics `FK(q)`, and motor torques.

## Why Can Parameter Tuning Alone Never Close the Sim-to-Real Gap?

The sim-to-real gap is the mismatch between simulated rules and physical reality. Lecture 3 identifies five distinct sources of this gap:

- Sensing errors between noisy camera readings and exact simulator state.
- Parameter non-identifiability, where one test cannot separate mass, friction, and damping.
- Model-form limits, such as treating bendable rubber as stiff rigid bodies.
- Physical loop delay of 50 to 100 milliseconds between sensing and motor response.
- Sharp contact mode boundaries and finite solver passes that flip stick versus slip.

A rigid-body simulator is an exact oracle only for its written equations. Changing mass or friction numbers cannot create rubber compliance or motor delay when those mechanisms do not exist in the equations.

## Why Do Single-Direction Calibration Tests Mislead Engineers?

Suppose an engineer calibrates PushT by pushing the T-block straight through its center. Many pairs of heavier mass and lower friction produce the exact same straight slide.

Because that test never pushes off-center, it never excites rotational inertia or stick-slip spin boundaries. Later, when the policy pushes near the tip of the T-block, the real block spins differently than predicted. Hybrid fixes combine broad excitation, domain randomization, residual dynamics learning, and explicit delay models.

## A Concrete Worked Example

Follow one `env.step(action)` call in PushT. The policy sends a 100-millisecond command toward the upper stem of the T-block. The wrapper sets target `p* = p_t + 100 a_t`.

Over 10 substeps of 10 milliseconds each, PD control moves the pusher toward `p*`. On substep 4, narrow-phase checks detect off-center contact on the stem. The contact impulse changes both speed and spin while friction stays within `mu j_n`. Ten solver passes settle wall contacts, and substep 10 renders the new pixel frame `o_{t+1}`. On a real robot with 80 milliseconds of lag and a soft rubber tip, contact arrives later and grips differently, causing divergence.

## What Would Prove This Explanation Wrong?

Test a real pushing task with compliant rubber contact and 80 milliseconds of motor delay. Keep a zero-delay rigid-body Pymunk simulator with no compliance term. If tuning only rigid-body mass and friction removes rollout divergence across off-center pushes, the model-form boundary claim fails.

When the simulator itself is the final target world, such as a pure video game, no sim-to-real gap exists.

## Source Notes and Boundaries

- Primary source: `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt` (pages 4–64, complete read).
- Key sections: PushT wrapper (pages 4–15), two clocks, PD control, and semi-implicit Euler (pages 16–32), contact impulses and solver passes (pages 33–44), 3D engines (pages 45–55), and sim-to-real gap sources (pages 56–64).
- Boundary: this lecture details 2D rigid-body simulation and introduces 3D concepts at recognition level without deriving full 3D Lagrangian dynamics.
