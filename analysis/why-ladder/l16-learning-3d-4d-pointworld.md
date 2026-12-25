---
title: "Learning 3D and 4D World Models: PointWorld and 3D Flow"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
source: "raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt"
sha256: "e6c5145e4868ca196a25cfa53eee862bb9ed082f731ae4beee6d0ec21df4d5a3"
inspection_scope: "complete_source_read"
---

# Learning 3D and 4D World Models: PointWorld and 3D Flow

Turning a recorded video into a 3D replay differs from predicting a new robot push. A replay tracker already has future camera frames in hindsight. Forecasting a new action hits a sample-support limit: the model only knows responses backed by paired action-outcome data.

## Why Does Passive 3D Reconstruction Fail to Predict Robot Actions?

Feed-forward 3D models (DUSt3R, VGGT, VGGT-Omega) map raw camera views to 3D points and camera poses. Recurrent models such as CUT3R update a persistent state $h_t = U(h_{t-1}, I_t)$ as new views arrive. Spatial generators (Hunyuan3D 2.1, TRELLIS.2, GEN3C, Lyra 2.0) draw unseen camera angles from persistent 3D caches.

All of these answer a view query: what does this scene look like from another angle? They cannot answer an intervention query: how does the scene change under two different actions? Passive multiview video never shows what happens when a robot pushes a cup versus missing it.

## Why Is 4D Replay Tracking Different From Future Forecasting?

Models such as St4RTrack, SpatialTrackerV2, and D4RT recover 3D geometry and track named surface points across recorded video. Fixed point identity separates real object motion from camera motion. For example, D4RT answers space-time queries $q = (u, v, t_{\text{src}}, t_{\text{tgt}}, t_{\text{cam}})$ on observed clips.

At inference time, however, hindsight trackers see the whole recorded event. A forecasting world model receives zero future frames ($I_{>t}$ does not exist yet). It must predict where scene points move before the robot touches anything.

That difference changes what training data can teach. Passive tracking labels show what already moved in recorded clips. Forecasting needs paired evidence linking specific commands to the surface motions that followed.

## Why Does PointWorld Put the Scene and Robot Action in One 3D Frame?

Action-conditioned 3D world models (VPM, PointWAM, 3DPWM, and PointWorld) forecast motion directly in 3D space. PointWorld turns the RGB-D camera view into 3D scene points. It also turns the planned robot command into 3D action points using known forward kinematics.

Putting scene points and planned arm points in one shared 3D frame makes contact explicit. The network sees directly where fingers will meet surfaces. It then predicts future 3D point flow in one forward pass: $\hat{X}_{i, t+k} = X_{i,t} + \Delta \hat{X}_{i,k}$.

Keeping each point's identity fixed avoids creating an unordered new cloud from scratch. Persistent 3D point anchors also stop spatial drift across viewpoints. In `lab03_spatial_3d_loop_closure`, persistent 3D anchors cut 360-degree loop-closure error from 11.21 pixels down to 1.02 pixels. That is a 10.96x error drop.

## Why Must Training Upweight Moving Points Over Stationary Backgrounds?

Most points in a room belong to walls, floors, and tables that stay still. Plain squared-error loss rewards a lazy model that predicts zero motion everywhere. Moving objects carry the real action signal yet occupy a small share of all points.

PointWorld trains on tracked point correspondences from recorded robot videos without manual 3D labels. Its movement-weighted loss $L_{\text{motion}} = \sum w_{i,k}\,\rho(\hat{X}_{i, t+k} - X^*_{i, t+k})$ raises weights $w_{i,k}$ on moving points. That forces the model to learn contact shifts instead of hiding behind static walls.

## Why Do 3D Point World Models Still Need Short Chunks and Fresh Checks?

Even shared 3D geometry cannot see hidden backs of objects, mass, friction, or soft compliance. When a planned move leaves the region covered by past paired interactions, sample support thins out. Prediction uncertainty then rises fast.

To stop small slips from piling up, PointWorld forecasts short motion chunks. A planner scores candidate moves, runs one brief slice, and captures a fresh RGB-D view. Closed-loop reobservation resets small geometric errors before the next contact.

## Why Do Four Separate Checks Matter When Evaluating 3D World Models?

Page 61 lists four checks for any learned 3D world model. Those checks are correspondence accuracy, action response, long rollouts, and closed-loop use. Passing passive 3D correspondence alone never proves a model reacts properly to a push.

A model can also look clean on one-step forecasts yet fail when a planner actually uses it. Closed-loop testing exposes whether predicted contact shifts help a robot pick better real moves.

## Why Does Passive 3D Replay Still Work When Nobody Touches the Scene?

Action-conditioned dynamics are not needed for every visual task. If a scene never changes when touched, passive 3D replay is enough. The same holds if you only want to fly a camera around an already-recorded event. The sample-support limit appears the moment you ask what a new action will cause.

## A Concrete Worked Example

Suppose a surgical team builds a model that turns recorded laparoscopic videos into clean 3D replays. They now expect it to preview how tissue stretches under a new clamp path.

Replaying recorded surgery uses future frames as hindsight evidence. Previewing a new clamp pull is an intervention forecast.

To predict tissue stretch, the team needs paired clamp-action and tissue-response examples. They also need shared 3D tool-tissue geometry and frequent visual checks because tissue stiffness stays hidden.

## Plain-Word Glossary

- **Feed-Forward Pointmaps (DUSt3R, VGGT, CUT3R):** Networks mapping images directly to 3D points and cameras.
- **4D Tracking (St4RTrack, SpatialTrackerV2, D4RT):** Following named 3D surface points across an already-recorded video.
- **3D Point Flow ($\hat{X}_{i,t+k} = X_{i,t} + \Delta \hat{X}_{i,k}$):** Forecasting future 3D shifts of initially sampled points with fixed identity.
- **PointWorld:** A single-pass 3D world model placing RGB-D scene points and robot kinematics in one shared frame.
- **Movement-Weighted Loss:** Upweighting moving points so stationary backgrounds do not drown out contact learning.
- **View vs Intervention Query:** Asking how an event looks from another camera versus how two actions change the future.

## What Would Prove This Explanation Wrong?

Hold the initial 3D scene fixed and feed two distinct robot actions: one pushing an object and one passing beside it (slide 45). Test a model trained only on passive multiview video without paired action-response data. If it predicts exact contact shifts, or stays accurate over long open-loop rollouts without fresh checks, these claims fail.

## Sources and Boundaries

- **Source:** `raw-material/extracted/lecture-16-learning-3d-4d-world-models.txt`.
- **Spans:** Pages 3–7 and 40 (tracking vs forecasting); pages 8–24 (DUSt3R, VGGT, CUT3R, NeRF, 3DGS); pages 25–29 (spatial generation, view vs intervention); pages 30–39 (St4RTrack, SpatialTrackerV2, D4RT); pages 41–56 (VPM, PointWAM, 3DPWM, PointWorld); pages 57–61 (limits, evaluation checks).
- **Labs:** `lab03_spatial_3d_loop_closure` in `data/exports/lab-verification-results.json`.
- **Boundaries:** Presents architectures, equations, and conceptual distinctions. It does not report head-to-head numerical tables comparing PointWorld, VPM, PointWAM, and 3DPWM.
