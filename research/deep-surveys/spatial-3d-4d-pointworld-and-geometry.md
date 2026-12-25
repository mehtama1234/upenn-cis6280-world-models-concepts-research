# Why 2D Video Rollouts Lose Object Permanence and How Persistent 3D PointWorld Fixes Loop Closure

- `review_status`: `draft_awaiting_meaning_review`
- `claims_allowed`: `false`
- **Evidence Scope:** Grounded strictly in verified local sources inside `upenn-cis6280-world-models-concepts-research`:
  - `raw-material/extracted/lecture-15-3d-4d-representations.txt` (60 slides)
  - `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt` (63 slides)
  - `raw-material/resources/fetched/marble-world-labs.txt`
  - `raw-material/resources/fetched/a-functional-taxonomy-of-world-models-world-labs.txt`

**Why do 2D frame-by-frame video simulators forget where objects sit after a camera turns 360 degrees, and why does anchoring predictions in persistent 3D point coordinates eliminate that drift?**

## 1. Separating World Geometry from Camera Rendering
Lecture 15 establishes a foundational boundary: a 2D video frame is only a camera projection ($P_{\text{cam}} = K[R \mid t]$) of a 3D dynamic scene. Predicting strictly in 2D image space entangles camera motion, occlusion, and lighting with object geometry, causing loop-closure drift when a camera orbits 360 degrees and revisits an earlier view. In `lab03_spatial_3d_loop_closure`, an unanchored 2D rollout accumulates `11.21` pixels of loop-closure reprojection error, whereas persistent 3D point anchors reduce that error by `10.96x` down to `1.02` pixels.
- **Static 3D Representations:** Depth/pointmaps, meshes, sparse voxels / signed distance fields (SDFs), Neural Radiance Fields (NeRF volume rendering), and 3D Gaussian Splatting (3DGS tile rasterization).
- **Dynamic 4D and Physical State:** Persistent 3D point trajectories, scene flow, canonical deformations (D-NeRF, 4DGS, MoSE3, Neural Jacobian Fields), and physical parameters (mass, inertia, friction, restitution, elasticity, viscosity).

## 2. From 3D Geometry Recovery to Action-Conditioned 4D Prediction
Lecture 16 traces the progression from reconstruction to controllable 4D world modeling:
- **Feed-Forward 3D Geometry:** Pointmap regressors (DUSt3R, VGGT, VGGT-$\Omega$, CUT3R) infer metric/relative 3D structure directly from multi-view images without per-scene optimization.
- **Hindsight 4D Tracking vs. Future Forecasting:** Trackers (St4RTrack, SpatialTrackerV2, D4RT) recover motion in hindsight, whereas action-conditioned 3D/4D world models (VPM, PointWAM, 3DPWM, **PointWorld**) predict future 3D point trajectories directly from robot actions.
- **PointWorld Mechanism:** Embeds both scene points and robot forward-kinematics points in one shared 3D coordinate frame, trains with movement-weighted loss so static background points do not drown out moving objects, and executes closed-loop MPC re-observation.

## 3. World Labs Functional Taxonomy and Marble
The fetched World Labs taxonomy distinguishes **Renderers** (2D video generators with abundant internet data but weak 3D permanence) from **Simulators** (persistent 3D worlds such as Marble that enforce spatial consistency) and **Planners**.

## 4. What Evidence Does Not Establish
Local sources show clear geometric consistency gains from persistent 3D point representations, but highlight acute 3D/4D training-data scarcity and open challenges in modeling non-rigid contact deformation and hidden interior mass properties from visual observations alone.
