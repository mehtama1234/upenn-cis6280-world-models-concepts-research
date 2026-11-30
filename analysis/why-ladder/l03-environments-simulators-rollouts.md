# Environments, Simulators, and Rollouts: Inside Executable Physics and the Sim-to-Real Gap

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l03-environments-simulators-rollouts`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt`
- **SHA-256:** `3dad7706e803d256f27cf219c9a5bda53e7ea1a5c17f84e7bc5df8ae95b080e0`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** An executable physics simulator (demonstrated via PushT in Gymnasium and Pymunk) turns each high-level policy action into a multi-stage transition pipeline—relative target conversion, K=10 physics substeps per 100 ms control interval, PD feedback control, semi-implicit Euler integration, broad/narrow contact detection, normal/friction impulse resolution, and multi-pass contact solver iterations—making experience repeatable, branchable, and parallelizable while exposing the exact structural sources of the sim-to-real gap.
2. **Why it helps:** Inspecting every link inside env.step(action) reveals exactly which physical assumption—missing compliance, uncalibrated mass/friction, 50-100 ms loop delay, finite step size, or a sharp contact mode boundary between sliding and sticking—causes a simulated rollout to diverge from physical reality, guiding targeted hybrid fixes instead of blind tuning.
3. **Why that matters (`boundary_constraint` limit):** A rigid-body simulator is an exact oracle only for its specified equations; changing numerical parameter values cannot create a physical mechanism missing from its model form, and finite time steps or solver passes can flip which contact mode activates at a boundary.
4. **Simple picture:** A crisp wind-tunnel scale model of a paper airplane lets you test a hundred wing folds in minutes, but if the model treats paper as stiff metal, no amount of tweaking weight numbers will reproduce a wing bending in a real gust.
5. **Disproof test:** Take a real pushing task with compliant rubber contact and 80 ms actuator latency; if tuning only rigid-body mass and friction parameters in a zero-delay Pymunk simulator eliminates rollout divergence across off-center pushes without adding delay or compliance, the model-form boundary claim is disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `rules`, `step`, `contact`, `delay`, `gap`
- **Question & purpose:** If a physics simulator runs the laws of motion fast and cleanly on a computer, why do plans trained inside it still fail on a real robot?
- **Plain answer:** A physics simulator is a world built from chosen rules, not a copy of reality. Each time a helper picks a move, the engine breaks that move into tiny time steps. It checks where shapes touch, computes a brief push at each contact, and updates spin and speed. Even tiny gaps between those rules and real life grow over a rollout. Real parts bend, real commands suffer delay, and a tiny shift in contact can flip sliding into sticking. Tweaking numbers inside rigid rules cannot add missing physics.
- **Answer-changing condition:** If the simulator itself is the final target world, such as a pure video game or software testbed, there is no real-world gap and simulated rollouts suffice.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Practicing parallel parking in a driving video game lets you reset and try fifty angles safely, yet the real car feels different because real tires flex, steering lags slightly, and wet pavement changes grip abruptly.
- **What the analogy does NOT preserve:** A human driver naturally adapts on the fly to tire flex and steering lag using broad prior experience, whereas a policy trained strictly in simulation can actively exploit tiny numerical bugs or contact solver artifacts that do not exist in physical reality.
- **Unfamiliar transfer puzzle:** An aerospace team calibrates a drone landing simulator by dropping the drone straight down onto a flat pad until simulated and real bounce heights match. When they deploy the landing policy in crosswinds with tilted landings, the real drone flips over. Why did matching the vertical drop fail to close the gap?
- **Same mechanism:** Just as a single center push in PushT fails to separate mass, friction, and damping or expose off-center rotation and contact mode flips, a pure vertical drop neither excites lateral friction/spin parameters nor tests the sharp stick-slip boundary.

### Transfer Rubric

- **Strong:** Explains that a vertical drop leaves horizontal friction, rotational inertia, and tilted contact mode boundaries unexcited, and notes that unmodeled compliance or control delay can flip the active contact behavior during tilted landings.
- **Partial:** Notes that the simulator was not tested in crosswinds or tilted drops, but does not identify parameter non-identifiability or sharp contact mode switches as the underlying mechanism.
- **Misconception:** Claims the team simply needs a smaller numerical time step or more vertical drop trials, missing that unexcited modes and missing physical mechanisms cannot be fixed by repeating the same experiment.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Environment interface vs. transition mechanism** | The clean wrapper (like Gymnasium's reset and step) that defines actions, observations, and rewards, separated from the engine (like Pymunk) that actually advances physical state. |
| **Semi-implicit Euler integration** | Updating velocity first and then advancing position with that new velocity, which is more stable for mechanical motion and changes the exact substep when first contact occurs. |
| **Contact impulse (J) and lever arm (r)** | A brief collision force compressed into one instantaneous velocity jump that changes both straight-line speed (J / m) and spin ((r x J) / I) when hitting off-center. |
| **Contact mode boundary** | The sharp switch between separating, sliding, and sticking where a tiny shift in approach flips the active equations and causes gradients to jump or vanish. |
| **Sim-to-real gap** | The mismatch between a simulator's specified world and physical reality, entering through sensing, uncalibrated parameters, missing model forms, loop delay, and numerical contact modes. |

### Evidence Boundaries

- **Boundaries:** The lecture dissects 2D rigid-body simulation (PushT/Pymunk) in full mathematical detail and introduces 3D articulated concepts (quaternions, forward kinematics, MuJoCo/Genesis) at recognition level without deriving 3D Lagrangian dynamics or training a learned neural surrogate yet.
- **Verification script:** `none`
- **Source spans:**
  - Pages 4-15: PushT rigid-body roles (static boundary, kinematic pusher, dynamic T-block, goal overlay), internal state s_t vs pixel observation o_t, Gymnasium reset/step wrapper, and why simulation enables control, branching, scale, and inspection.
  - Pages 16-32: Exact env.step(action) pipeline — relative target p* = p_t + 100 a_t, Pymunk Body/Shape/Space, PD control a_cmd = k_p(p* - p) - k_d v, semi-implicit Euler vs Forward Euler contact timing, and two clocks (10 Hz control interval = 100 ms vs K=10 physics substeps of dt=10 ms).
  - Pages 33-44: Contact physics — broad-phase bounding boxes and narrow-phase geometry, contact point c / normal n / tangent t, closing speed v_n = v_rel . n, off-center lever arm torque Delta omega = (r x J) / I, effective mass normal impulse, Coulomb friction |j_t| <= mu j_n, and space.iterations = 10 multi-contact solver passes.
  - Pages 45-55: Extension from 2D PushT to 3D articulated robots (position + rotation matrix/quaternion, revolute/prismatic joint coordinates q, forward kinematics FK(q), motor torque, MuJoCo/Genesis) and rollout generation (reset, branch, repeat, parallelize).
  - Pages 56-64: Five sources of the sim-to-real gap (sensing/state estimation, parameter non-identifiability from a single center push, rigid vs compliant model form, 50-100 ms physical delay, sharp contact mode boundaries) plus coverage vs speed tradeoffs and four hybrid remedies.
