# upenn-cis6280-world-models-concepts-research — Why Tracking Real 3D Points Stops Rooms From Warping When You Turn Around

---
title: "A Model That Predicts Flat Pixels Forgets What Was Behind the Camera When It Turns Around"
slug: "spatial-3d-4d-pointworld-and-geometry"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A Model That Predicts Flat Pixels Forgets What Was Behind the Camera When It Turns Around

A camera image is only a flat 2D projection of a 3D physical scene. When a world model predicts only 2D pixels, turning the camera around makes rooms drift out of place. This survey traces Lectures 15 and 16 and the World Labs taxonomy from static 3D geometry to 4D point forecasting.

Verified local sources:
- `raw-material/extracted/lecture-15-3d-4d-representations.txt`
- `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt`
- `raw-material/resources/fetched/marble-world-labs.txt`
- `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`
- `data/exports/lab-verification-results.json` (`lab03_spatial_3d_loop_closure`)

## Flat Pixel Predictors Lose Room Alignment the Moment a Camera Orbits Back to Where It Started

Lecture 15 starts with a strict geometric boundary. Every 2D image frame is a camera projection $P_{\text{cam}} = K[R \mid t]$ of a 3D scene. That flat projection mixes camera movement, occlusion, lighting, and true shape into one pixel grid.

When a 2D video model predicts one frame at a time without 3D memory, small projection errors add up at every turn. As the camera orbits `360` degrees and returns to its starting angle, objects no longer line up.

The model violates the boundary constraint of a rigid 3D space. Lab 03 (`lab03_spatial_3d_loop_closure`) measures this exact loop-closure drift numerically.

An unanchored 2D frame-by-frame rollout ends a `360`-degree orbit with `11.21` pixels of reprojection error. Anchoring the rollout to persistent 3D points cuts that error to `1.02` pixels. That is a `10.96x` reduction in drift.

This claim would be disproved if a purely 2D causal video model kept sub-pixel loop closure across arbitrary `360`-degree orbits without 3D coordinates or infinite frame history.

## Every 3D Format Trades Fast View Rendering Against Exact Collision Geometry

Lecture 15 compares five static 3D formats used to store scene structure. Depth maps and pointmaps store 3D coordinates directly per pixel. That layout makes them easy to predict from camera frames.

Triangle meshes store explicit flat surfaces for contact physics. Sparse voxels and signed distance fields store volumetric occupancy and distance to the nearest surface.

Neural Radiance Fields, or NeRFs, model a scene as a continuous function rendered by marching rays through volume density. 3D Gaussian Splatting, or 3DGS, replaces slow ray marching with explicit 3D ellipsoids drawn by fast tile rasterization.

Each format faces a direct engineering trade-off. Fast rasterization renders novel camera views at high frame rates. Meshes and signed distance fields instead support exact collision checks directly.

## Static 3D Maps Freeze Moving Scenes and Still Hide Mass and Friction

Real rooms do not stay frozen while a robot acts. Lecture 15 extends static 3D maps into dynamic 4D formats that track how geometry changes over time.

Common dynamic forms include persistent 3D point trajectories, dense 3D scene flow, and canonical deformation fields. Systems using these forms include D-NeRF, 4DGS, MoSE3, and neural deformation-gradient fields.

Even exact 4D surface motion leaves key physical properties hidden. Two identical-looking boxes can behave very differently when pushed because their interiors differ.

Lecture 15 lists six physical variables that geometry alone does not reveal: mass, inertia, friction, restitution, elasticity, and viscosity. The root limit here is missing information. Visual geometry shows where surfaces move after contact, not the hidden mass or friction that governs future force responses.

## Feed-Forward 3D Regressors Recover Room Geometry in One Pass Instead of Slow Per-Scene Fitting

Early 3D methods such as classic NeRF and 3DGS needed minutes or hours of per-scene gradient fitting for every new room. That waiting limit made them too slow for live robot perception and online world modeling.

Lecture 16 traces the move to feed-forward 3D geometry regressors. Models such as DUSt3R, VGGT, VGGT-$\Omega$, and CUT3R predict relative or metric 3D pointmaps straight from multi-view images in one forward pass.

Removing per-scene fitting drops geometry recovery time from minutes to fractions of a second. Downstream planners can then query 3D structure right after the camera moves.

If per-scene optimization already finished inside one robot control tick, feed-forward regressors would offer no speed gain. Their benefit comes directly from removing iterative test-time fitting.

## Tracking Past 4D Motion in Hindsight Does Not Predict How a New Action Will Move an Object

Lecture 16 draws a clear boundary between reconstructing past motion and forecasting future motion. Hindsight 4D trackers include St4RTrack, SpatialTrackerV2, and D4RT.

They inspect a recorded clip and trace how 3D points moved across past frames. Hindsight trackers explain what already happened. They do not predict what happens if a robot pushes an object differently.

Action-conditioned 3D and 4D world models solve that forward control task. Examples include VPM, PointWAM, 3DPWM, and PointWorld.

Given current 3D scene points and a planned action sequence, they forecast future 3D point trajectories before the arm moves. That turns passive 4D perception into an interactive simulator for planning.

## Putting Robot Joints and Scene Points in One Shared 3D Frame Keeps Contact Grounded

PointWorld addresses two practical limits in 3D manipulation planning. First, robot commands often live in joint-angle space while the scene lives in camera pixels. Learning a cross-space map between them takes huge amounts of robot data.

PointWorld embeds both 3D scene points and robot forward-kinematics points inside one shared metric 3D frame. Putting both in one frame makes contact readable as geometric distance between robot points and object points.

Second, most points in a room belong to the static table and static background. A uniform loss over all points spends most of its gradient on stationary points.

PointWorld trains with a movement-weighted loss that focuses capacity on moving objects and contact zones. At test time, it runs closed-loop Model Predictive Control with regular re-observation to clear remaining drift.

A direct disproof test removes movement weighting and checks whether static points hurt object-motion accuracy.

## Persistent 3D World Models Remain Bottlenecked by Scarce 3D Data and Hidden Contact Physics

The World Labs functional taxonomy separates 2D video Renderers from persistent 3D Simulators such as Marble and from Planners. Renderers benefit from huge internet video sets.

Persistent 3D Simulators instead enforce spatial consistency across free camera motion and loop closure. Local sources verify large geometric gains, including the `10.96x` loop-closure drop from `11.21` pixels to `1.02` pixels in Lab 03.

They do not establish that 3D point models solve every contact problem. Annotated 3D and 4D action data remains far scarcer than 2D video.

Visual point clouds also cannot directly observe non-rigid interior deformation. Hidden mass and friction remain invisible until physical contact happens.

---

---
id: domain_synthesis:spatial-3d-4d-pointworld-and-geometry
title: "Why Persistent 3D Points Stop Rooms From Warping on Full Turns"
source: "research/deep-surveys/spatial-3d-4d-pointworld-and-geometry.md"
source_sha256: "74ab3e196c54ced096b370df69bebcc36d01e52065dbd0af8ac6bc06830160a9"
inspection_scope: "complete_source_read"
fundamental_limit: "boundary_constraint"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Persistent 3D Points Stop Rooms From Warping on Full Turns

Flat 2D video simulators often rearrange furniture after a camera spins 360 degrees. Image-plane prediction entangles camera motion with object geometry and lacks any fixed spatial anchor.

This brief draws on CIS 6280 Lectures 15–16 and World Labs Marble/Taxonomy. It explains why explicit 3D and 4D world state enforces multi-view consistency.

## Why do 2D video rollouts fail 360-degree loop closure?

A pure 2D predictor forecasts how pixels shift from one frame to the next. Once a wall or table rotates out of view, it exits the model's finite temporal context window.

Small per-frame pixel slips accumulate throughout the turn. When the camera returns to its starting angle, the generator invents fresh pixels that miss the original layout.

Physical space obeys rigid 3D geometric laws, creating a `boundary_constraint` limit. Raising 2D resolution or frame rate does not fix unanchored loop-closure drift.

## Why does separating 3D world state from camera projection fix drift?

Spatial 3D and 4D world models store scene geometry independently of any single camera view. Common structures include pointmaps (DUSt3R, VGGT), 3D Gaussian splats (3DGS), and persistent 3D point clouds (Marble, PointWorld).

To render a new viewpoint, the system projects persistent 3D coordinates through the exact camera pose. Every object stays locked to fixed metric coordinates across full 360-degree turns.

Objects temporarily blocked behind occluders remain intact in 3D memory. They do not evaporate when they leave a short 2D frame buffer.

## Why does PointWorld put scene points and robot joints in one 3D frame?

Static 3D maps cannot predict how objects move when a robot pushes them. PointWorld extends persistent 3D geometry into dynamic 4D action-conditioned point flow.

It computes robot joint positions through forward kinematics inside the same 3D coordinate frame as scene points. That shared metric space grounds physical contact directly.

During 4D training, a movement-weighted loss up-weights moving object points. Otherwise, thousands of static background points would drown out small manipulated objects.

## Why does the verification lab confirm an 11x loop-closure gain?

In `lab03_spatial_3d_loop_closure` (`data/exports/lab-verification-results.json`), an agent completes a 360-degree camera orbit and measures reprojection error:

- **Unanchored 2D frame-by-frame rollout:** `11.21` pixels of loop-closure reprojection error.
- **Persistent 3D point anchors:** `1.02` pixels of loop-closure reprojection error.
- **Error reduction factor:** `10.96x` lower geometric drift across the full orbit.

Explicit 3D coordinates keep views aligned without relying on finite frame history.

## Why do explicit 3D point models still hit data and physics limits?

Annotated 3D and 4D geometric training datasets are orders of magnitude scarcer than 2D internet video. Scaling action-conditioned 4D point flow to internet volume remains unsolved.

Purely visual 3D points also hide interior physical properties such as mass, friction, and stiffness. Soft contacts still require closed-loop MPC re-observation to correct model errors.

## Why does this transfer to inspection drones and how can it be disproved?

Consider an inspection drone orbiting a boiler room 360 degrees with a 2D autoregressive predictor. Returning to the doorway, the main shutoff valve has shifted two feet left.

Replacing 2D frame prediction with persistent 3D points or 3DGS projected by camera pose locks valve coordinates. Loop closure holds across the full orbit.

This claim would be disproved if a pure 2D video predictor matched persistent 3D loop-closure error across unseen rooms.

Lectures 15–16 do not establish how to scale 4D point-flow datasets to 2D video volume.
