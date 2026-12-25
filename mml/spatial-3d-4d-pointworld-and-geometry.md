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
