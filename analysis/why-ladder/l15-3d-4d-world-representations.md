---
title: "3D and 4D World Representations: From Radiance Fields to Pointmaps"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-15-3d-4d-representations.txt"
sha256: "945edac2ed1e54affc2dcb63e1e0a35dee5146f17aeac3570d54d433afbea403"
inspection_scope: "complete_source_read"
---

# 3D and 4D World Representations: From Radiance Fields to Pointmaps

A single flat picture drops depth, hides backs of objects, and conceals weight and speed. Two rooms can look identical in one photo yet move differently after the same push. Explicit 3D and 4D representations address this information limit by separating world state from the camera.

## Why Can't Flat 2D Images Keep Geometry Consistent Across Camera Turns?

A pinhole camera maps every 3D point onto a 2D pixel via $P_{\text{cam}} = K[R \mid t]$. That projection flattens an entire viewing ray onto one screen dot and discards depth. Without stored 3D coordinates, a 2D model must re-guess hidden geometry on every camera move.

Small frame-by-frame guesses drift apart over a full turn. In `lab03_spatial_3d_loop_closure`, an unanchored 2D rollout drifts by 11.21 pixels after a 360-degree turn. Persistent 3D point anchors cut that error by 10.96x down to 1.02 pixels.

Separating world state from rendering fixes this loop cleanly (pp. 3–7). Physics advances the 3D state via $(s_t, a_t) \to s_{t+1}$. The camera then renders any requested view via $o_t = \text{render}(s_t)$.

## Why Do Different 3D Structures Trade Off Editing, Sharpness, and Memory?

Storing 3D space forces a choice of discrete data structure. Pointmaps assign one 3D position to every pixel using depth: $X_c(u, v) = d(u, v) K^{-1} [u, v, 1]^T$. Point clouds stay easy to store, yet they lack explicit surface links.

Triangle meshes $(V, F)$ define sharp surfaces and render fast. However, meshes struggle when soft objects tear or split. Sparse voxel grids and Signed Distance Fields ($d(x) = 0$ on surfaces) handle splits cleanly. Still, dense grids burn memory quickly at fine resolution.

## Why Does 3D Gaussian Splatting Render Faster Than NeRF Ray Marching?

A Neural Radiance Field (NeRF) stores a scene inside a network $f_\theta(x, d) = (c, \sigma)$. To render one pixel, the camera marches along a ray and queries the network at many 3D points. Each query returns color $c$ and optical density $\sigma$.

Even with sparse skipping (NSVF) or hash grids (Instant-NGP), nearby rays repeat many queries. 3D Gaussian Splatting (3DGS) replaces ray queries with explicit smooth 3D ellipsoid blobs. Each blob stores a center, 3D shape, opacity, and color.

For a new view, visible blobs project once onto 2D footprints ($\Sigma_{\text{px}} \approx J R \Sigma R^T J^T$). The renderer then blends those footprints front-to-back across screen tiles. That eliminates repeated neural calls along every ray.

## Why Does Tracking 4D Motion Need Fixed Point Identity Over Time?

Optical flow only measures 2D pixel shifts between two neighboring frames. It mixes object motion with camera panning. 3D scene flow and point trajectories $X \in \mathbb{R}^{N \times T \times 3}$ track named surface points in one fixed world frame.

Keeping point identity fixed separates real object motion from camera motion. Dynamic models such as D-NeRF and 4DGS store one reference shape plus a time warp $x_t = \Phi_t(x_{\text{ref}})$. Rigid or articulated parts use SE(3) poses (MoSE3) or local warps (Neural Jacobian Fields). Any hidden surface still enters occlusion uncertainty until it reappears.

## Why Is Even Perfect 3D Shape Not Enough to Predict a Push?

Geometry and color describe how a room looks right now. They do not tell you how objects react to force. A heavy bowling ball and a hollow plastic ball can share the exact same color and shape.

Advancing physical time needs explicit state variables (pp. 50–60). Rigid bodies need pose, velocity, mass, inertia, friction $\mu$, and restitution $e$. Deformable solids and fluids need Young's modulus $E$, Poisson's ratio $\nu$, density $\rho$, and viscosity $\eta$.

For fluids, tracking individual mesh triangles fails as liquids splash and merge. Neural Flow Maps solve this by pairing sparse grid features with a small network. That hybrid stores a continuous velocity field directly inside a physics solver.

## Why Do Flat Pictures Still Suffice When Nothing Moves or Hides?

Explicit 3D and physical state carry real modeling cost. If a camera never moves, nothing hides behind anything else, and no new push occurs, flat pictures can suffice. The information limit bites only when you change viewpoints or intervene with actions.

## A Concrete Worked Example

Suppose a sports analyst has one overhead video of two identical curling stones sliding on ice. The analyst wants a rink-side view and a forecast of where both stones go after contact.

The overhead view drops stone height and side appearance. It also hides stone mass and ice friction.

Separating 3D shape from the camera enables the new rink-side angle. Tracking velocity, mass, and surface friction supplies the missing state needed to predict post-collision paths. Higher video resolution from the overhead camera alone never reveals those hidden quantities.

## Plain-Word Glossary

- **Pinhole Camera ($P_{\text{cam}} = K[R \mid t]$):** The rule mapping 3D room coordinates to 2D pixel locations.
- **Pointmap:** A table pairing every pixel with its 3D coordinate using forward depth.
- **NeRF:** A continuous scene function returning color and density along marched camera rays.
- **3D Gaussian Splatting (3DGS):** Explicit 3D ellipsoid blobs projected once per view and blended across tiles.
- **Canonical Shape + Warp ($x_t = \Phi_t(x_{\text{ref}})$):** One reference 3D shape plus a time-varying motion rule (D-NeRF, 4DGS).
- **Neural Flow Maps:** Hybrid sparse-grid velocity fields used for fluid transport inside a physics solver.

## What Would Prove This Explanation Wrong?

Set up two scenes with identical RGB photos but opposite speeds or different masses and friction (slides 50–52). Test an appearance-only model that never stores 3D geometry, velocity, or material properties. If it predicts exact post-contact paths across new angles and unseen pushes, explicit 3D and physical state separation is unnecessary.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-15-3d-4d-representations.txt`.
- **Spans:** Pages 3–7 (explicit simulation loop); pages 11–15 (pinhole camera, pointmaps); pages 16–24 (meshes, voxels, SDFs); pages 25–36 (NeRF, NSVF, Instant-NGP, 3DGS); pages 37–49 (scene flow, point trajectories, SE(3), MoSE3, D-NeRF, 4DGS); pages 50–60 (physical state, Neural Flow Maps).
- **Labs:** `lab03_spatial_3d_loop_closure` in `data/exports/lab-verification-results.json`.
- **Boundaries:** Compares representation families conceptually and mathematically. It does not report benchmark leaderboards or quantitative dataset speedups.
