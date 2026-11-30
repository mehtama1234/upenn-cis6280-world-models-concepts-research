# Learning 3D and 4D World Models: PointWorld and 3D Flow

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l16-learning-3d-4d-pointworld`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt`
- **SHA-256:** `e6c5145e4868ca196a25cfa53eee862bb9ed082f731ae4beee6d0ec21df4d5a3`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Rather than stopping at static 3D reconstruction (DUSt3R, VGGT, CUT3R, NeRF, 3DGS) or hindsight 4D tracking over already-recorded video (St4RTrack, SpatialTrackerV2, D4RT), action-conditioned 3D world models like PointWorld express both the observed scene and the proposed robot motion as 3D points in one shared coordinate frame and predict future 3D point displacements (point flow) in a single forward pass before any future frames exist.
2. **Why it helps:** Using 3D geometry and tracking models during training turns recorded videos and robot commands into point-correspondence targets without needing manual 3D labels, while keeping point identity fixed separates actual surface motion from camera motion. Putting scene points and forward-kinematics robot action trajectories in the same 3D frame lets the model directly read where contact will occur and forecast short motion chunks that a planner can score and execute in a closed reobservation loop.
3. **Why that matters (`sample_support` limit):** A model trained only to reconstruct observed views or replay recorded videos has no training signal for how a scene responds to a new intervention. Learning action-conditioned 3D dynamics requires paired evidence of actions and resulting surface displacements, and finite interaction coverage plus unobserved friction or compliance still leave uncertainty whenever a proposed action departs from supported experience.
4. **Simple picture:** Think of the difference between watching a replay of a pool shot and calling a new shot before you strike the cue ball. A replay tracker can trace where every ball rolled because the video already happened. A forecasting model like PointWorld puts the current table layout and your planned cue-stick path on the same 3D map, predicts where each ball will move next, and checks the table again after a short tap so small mistakes do not pile up.
5. **Disproof test:** Hold the initial 3D scene observation fixed and feed two distinct robot actions—one that pushes into an object and one that passes beside it (as on slide 45). If a model trained only on passive multiview video or view-synthesis data predicts the correct contact-induced 3D point displacements without paired action-response training data, or if open-loop predictions stay accurate across long multi-contact rollouts without reobserving, then the sample-support and closed-loop constraints claimed here are wrong.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `replay`, `action`, `contact`, `future`, `check`
- **Question & purpose:** Why isn't a system that can turn a video into a 3D replay already able to predict what will happen when a robot reaches in and pushes something?
- **Plain answer:** Turning a recorded video into a 3D scene is a replay job because the motion has already happened on camera. Predicting the future before a robot moves is a different problem. You cannot just look at where points were; you have to learn how an action changes what happens next. To do that, the system places the visible room and the planned robot move on the same 3D map so it can see where contact will happen. During training, it learns from recorded moves and what followed them. At run time, it predicts a short slice of the future, lets the robot move briefly, and runs a fresh check so small errors do not grow.
- **Answer-changing condition:** If the scene never changes when touched, or you only want to move a camera around a recorded event without taking any new action, a 3D replay system is enough.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A sports coach drawing arrows on game film knows exactly where every player ran because the play is already recorded. Drawing a brand-new play on a whiteboard before kickoff requires knowing from past practice how defenders react when a runner cuts left or right, and adjusting as soon as the play unfolds.
- **What the analogy does NOT preserve:** Human players respond to intent and rules across the whole field, whereas a 3D point dynamics model predicts local geometric displacements of sampled surface points over short chunks and still misses hidden weight, friction, or unseen backs of objects.
- **Unfamiliar transfer puzzle:** A surgical training team built a system that reconstructs clean 3D animations of past laparoscopic videos, and now expects the same model to preview how tissue will stretch when a trainee pulls a new clamp path.
- **Same mechanism:** Reconstructing recorded surgery has all future frames available as hindsight evidence, whereas previewing a new clamp pull is an intervention forecast that requires paired pull-and-deformation training examples, shared tool-tissue geometry, and frequent visual checks.

### Transfer Rubric

- **Strong:** Distinguishes hindsight 3D replay from action-conditioned forecasting, notes that predicting tissue stretch requires paired tool-action and tissue-response examples in a shared 3D frame, and points out that hidden tissue stiffness and long rollouts require short-horizon reobservation.
- **Partial:** Recognizes that predicting a new clamp pull is harder than replaying video, but assumes adding more passive surgical videos without paired tool-action labels will solve the forecast.
- **Misconception:** Assumes that because the system outputs accurate 3D tissue motion on recorded videos, it already understands how tissue responds to any new tool motion.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Feed-Forward Pointmap Models (DUSt3R, VGGT, CUT3R)** | Learned networks that map raw images directly to 3D point positions and cameras, either across image collections or via a recurrent persistent state updated as new views arrive. |
| **4D Perception and Tracking (St4RTrack, SpatialTrackerV2, D4RT)** | Models that recover 3D geometry and follow the same named surface points across an already-observed video, separating object motion from camera motion. |
| **3D Point Flow (X_hat_{i,t+k} = X_{i,t} + Delta X_hat_{i,k})** | Predicting the future 3D displacement of each initially sampled scene point while keeping its point identity fixed, rather than generating an unordered new cloud. |
| **PointWorld** | An action-conditioned 3D world model that places RGB-D scene points and forward-kinematics robot action trajectories in one shared 3D frame to predict short chunks of scene motion in a single forward pass. |
| **Movement-Weighted Robust Loss (L_motion = sum w_{i,k} rho(X_hat_{i,t+k} - X*_{i,t+k}))** | A training objective that compares predicted and tracked future 3D locations on valid correspondences while upweighting moving points so stationary backgrounds do not drown out the learning signal. |
| **View Query vs. Intervention Query** | The distinction between asking what the same event looks like from another camera versus asking how the future changes under two different actions. |

### Evidence Boundaries

- **Boundaries:** The lecture lays out architectures, training signals, equations, and conceptual distinctions across 3D/4D learning papers; it does not report numerical benchmark tables or head-to-head accuracy comparisons between PointWorld, VPM, PointWAM, and 3DPWM.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3-7 & 40: Contrast between tracking observed motion (I_{<=t} and target event available) and forecasting unobserved future motion (I_{>t} not provided at inference).
  - Pages 8-24: Learning 3D geometry via reference 3D supervision (DUSt3R, VGGT, VGGT-Omega scene registers, CUT3R recurrent state h_t = U(h_{t-1}, I_t)) vs. image-supervised per-scene fitting (NeRF, 3DGS clone/split/prune).
  - Pages 25-29: Spatial generation (Hunyuan3D 2.1, TRELLIS.2, GEN3C 3D cache, Lyra 2.0 persistent spatial memory) and view query vs. intervention query.
  - Pages 30-39: Learning observed 4D motion (D-NeRF, 4DGS, St4RTrack dual pointmaps and reprojection, SpatialTrackerV2 joint refinement, D4RT query q=(u,v,t_src,t_tgt,t_cam)).
  - Pages 41-56: Future 3D forecasting (VPM, PointWAM, 3DPWM, and PointWorld: robot forward kinematics as 3D action points, single-pass point flow prediction, movement-weighted loss, closed-loop planning).
  - Pages 57-61: Limits of point predictions (partial observation, chunk temporal scope, rollout error, unobserved friction/compliance) and four evaluation checks (correspondence, action response, long rollouts, closed-loop use).
