# 3D and 4D World Representations: From Radiance Fields to Pointmaps

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l15-3d-4d-world-representations`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-15-3d-4d-representations.txt`
- **SHA-256:** `945edac2ed1e54affc2dcb63e1e0a35dee5146f17aeac3570d54d433afbea403`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of keeping 3D geometry and motion implicit inside 2D video frames or video latents, explicit 3D and 4D world representations store scene geometry, surface connectivity, local radiance primitives, 3D point trajectories, deformation maps, and physical properties separately from the camera renderer. Specifically, the lecture traces the shift from pinhole projection and pointmaps through meshes, sparse voxel and signed distance fields, NeRF ray marching, and 3D Gaussian rasterization to 4D tracks, canonical deformations, and physical state variables.
2. **Why it helps:** Separating world state from camera projection lets any new viewpoint query the same underlying 3D scene without re-guessing occluded geometry from flat images. Replacing per-sample neural ray queries with explicit 3D Gaussians projects each visible element once per view and blends its 2D footprint across covered tiles, eliminating repeated network evaluations along nearby rays. Explicitly storing velocities, mass, friction, restitution, elasticity, and flow maps supplies the causal state variables needed to advance time that appearance-only images omit.
3. **Why that matters (`information` limit):** A single 2D image collapses every 3D point onto a viewing ray, discards forward depth, hides occluded surfaces, and conceals velocity, mass, inertia, and contact parameters. Without storing these missing quantities in an explicit spatial and physical state, two scenes with identical current images can evolve in opposite directions after the same action.
4. **Simple picture:** Imagine looking at a single still photograph of a bowling ball and a hollow plastic ball painted identically on a table. The photograph shows their colors and outlines, but it hides how far away each sits, whether either is already rolling, and which one is heavy. A 3D and 4D world representation is like keeping a physical workshop notebook alongside the photo: it records each ball's exact place in the room, its surface shape, its speed, and its weight so you can walk around the table or predict what happens when you push one.
5. **Disproof test:** Show a system two scenes with identical current RGB appearances but opposite initial velocities or different masses and friction coefficients (as on slides 50-52). If an appearance-only representation predicts the correct post-contact trajectories across novel viewpoints and unseen pushes without inferring or storing 3D geometry, velocity, and material parameters, then explicit 3D/4D physical state separation is unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `shape`, `camera`, `depth`, `motion`, `weight`
- **Question & purpose:** Why can't a flat picture tell you what a room looks like from the side, or what will happen when you push an object in it?
- **Plain answer:** A flat picture drops the depth of every point in a room. Because of that, one picture cannot pin down the full shape of an object or what sits behind it. To see the same room from a new camera angle, you need to store where surfaces sit in space, not just colors on a screen. Even a full shape is not enough to predict a push. Two objects can share the exact same shape while having different motion and weight. A useful world model separates the hidden state of the room from the camera that looks at it. It tracks shape, depth, motion, and weight directly, then draws a picture from whatever angle you choose.
- **Answer-changing condition:** If the camera never moves, nothing is hidden behind anything else, and you only need to replay a fixed video rather than predict a new push, flat pictures alone can suffice.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** An architect's scale model of a theater lets you crouch down to check the sightline from any seat, while a single brochure photo locks you into one viewpoint. Adding movable stage pieces with real weights turns that static model into a rehearsal space where you can test how hard a stagehand must push a prop.
- **What the analogy does NOT preserve:** A wooden scale model is already solid and continuous by physical construction, whereas a computer representation must choose discrete structures like points, triangles, grids, or smooth blobs, and must explicitly handle tearing, hiding behind other objects, and time steps.
- **Unfamiliar transfer puzzle:** A sports analyst has a single fixed overhead video of two identical-looking curling stones sliding near each other on ice, and wants to predict both how they will look from a rink-side camera and where they will end up after a collision.
- **Same mechanism:** The overhead video drops height and side-view appearance and hides stone mass and ice friction. Separating 3D geometry from the camera lets the analyst re-render from rink-side, while tracking velocity and contact parameters supplies the missing information needed to predict the collision.

### Transfer Rubric

- **Strong:** Explains that switching to a rink-side view requires recovering 3D shape and depth separate from the overhead camera, and predicting the collision requires tracking each stone's velocity, weight, and surface slip rather than relying on a single still frame.
- **Partial:** Notes that you need a 3D model to change camera angles, but assumes knowing the stones' shapes and positions in one frame is enough to predict the collision without velocity or friction.
- **Misconception:** Claims that higher-resolution video from the overhead camera alone automatically reveals both the rink-side view and the exact post-collision paths.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Pinhole Camera Matrix (P_cam = K[R | t])** | The mathematical recipe that turns a 3D room coordinate into a 2D picture location using camera position, orientation, focal scale, and image center. |
| **Pointmap (X_c(u, v) = d(u, v) K^-1 [u, v, 1]^T)** | A table that assigns one 3D position to every picture dot by combining its viewing direction with its forward depth. |
| **Neural Radiance Field (NeRF, f_theta(x, d) = (c, sigma))** | A continuous scene function that returns color and optical density at any 3D query point and viewing direction, rendered by marching and blending samples along each camera ray. |
| **3D Gaussian Splatting (3DGS)** | An explicit collection of smooth 3D ellipsoid blobs with center, shape, opacity, and color that project once per view into 2D footprints and blend front-to-back across screen tiles. |
| **Scene Flow and Point Trajectories (X in R^{N x T x 3})** | Tracking the 3D displacement or full multi-step path of named surface points in one fixed world coordinate frame over time. |
| **Canonical Shape and Deformation Map (x_t = Phi_t(x_ref))** | Storing one reference shape and a time-dependent warping rule that moves reference points into their current positions, as in D-NeRF and 4D Gaussian Splatting. |
| **Neural Flow Maps** | A hybrid representation using sparse grid features and a small network to store a fluid velocity field and integrate finite-time material transport paths inside a physics solver. |

### Evidence Boundaries

- **Boundaries:** The lecture compares representation families conceptually and mathematically (formulas, trade-offs, and qualitative limitations such as mesh topology changes or occlusion uncertainty); it does not report benchmark leaderboards or quantitative speedups across datasets.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3-7: Contrast between implicit video world models and the explicit simulation loop (physics: (s_t, a_t) -> s_{t+1}, observation: o_t = render/sense(s_t)).
  - Pages 11-15: Pinhole camera model, intrinsics K, extrinsics [R|t], depth maps, and pointmaps X_c(u,v) = d(u,v)K^{-1}[u,v,1]^T.
  - Pages 16-24: Spatial and neural representations: point clouds, triangle meshes (V, F) and rasterization, dense/sparse voxel grids, occupancy/SDF (d(x)=0), and neural fields.
  - Pages 25-36: NeRF volume rendering, NSVF sparse skipping, Instant-NGP hash grids, and 3D Gaussian Splatting projection (Sigma_px ~ J R Sigma R^T J^T) and tile rasterization.
  - Pages 37-49: 4D motion representations: optical flow, 3D scene flow, point trajectories, occlusion uncertainty, rigid/articulated/deformable motion, SE(3) pose, MoSE3, Neural Jacobian Fields, D-NeRF, and 4DGS.
  - Pages 50-60: Physical state (pose, velocity, mass, inertia, friction mu, restitution e, Young's modulus E, Poisson's ratio nu, density rho, viscosity eta) and Neural Flow Maps inside a physics solver.
