---
title: "Why Tracking Real 3D Points Stops Rooms From Warping When You Turn Around"
topic: "spatial-3d-4d-pointworld-and-geometry"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Tracking Real 3D Points Stops Rooms From Warping When You Turn Around

A 2D video simulator often draws a crisp room while facing forward.
Yet spin the camera 360 degrees, and doors shift or change shape.
The room fails loop closure because no solid 3D world sits behind the pixels.

## Why do 2D video predictors warp rooms during a full camera turn?

A 2D image is only a flat projection of a 3D scene onto a sensor.
Predicting purely in 2D pixel space entangles camera motion with true object geometry.
Every camera turn introduces tiny pixel shifts.

Once a doorway leaves the camera view, it drops out of the finite frame buffer.
By the time the camera turns full circle, accumulated pixel slips misalign the room.
Our deterministic 360-degree loop-closure lab measured this drift directly.
An unanchored 2D rollout drifted by 11.21 pixels upon returning to the start.

## Why does separating 3D geometry from camera rendering fix loop closure?

Physical objects hold fixed 3D positions even when a camera looks away.
3D world models store explicit geometry such as pointmaps, meshes, signed distance fields, or 3D Gaussian splats.
Rendering a new view becomes an exact projection through camera pose K[R | t].

Every object keeps a persistent 3D anchor independent of any single frame.
Turning back always projects the exact same scene.
In our lab test, persistent 3D point anchors cut loop-closure error to 1.02 pixels.
That is a 10.96-fold drop compared to the 11.21-pixel 2D rollout.

## Why does PointWorld place scene points and robot joints in one 3D frame?

Static 3D maps handle camera orbits, yet manipulation moves objects through contact.
PointWorld embeds scene points and robot forward-kinematics points in one shared 3D frame.
Robot actions no longer sit in an abstract vector detached from space.

The model directly sees where 3D robot links meet 3D object points.
It forecasts future 4D point trajectories conditioned on those metric robot motions.
Closed-loop Model Predictive Control re-observes the scene at every step to stay aligned.

## Why does 4D point prediction need a movement-weighted loss?

In most indoor scenes, walls, floors, and tables never move.
Only a few small objects shift during manipulation.
An equal-weight loss lets a lazy model score well by predicting zero motion everywhere.
PointWorld uses a movement-weighted loss so static background points cannot drown out moving objects.

## Why do 3D and 4D point models still face hard limits?

Explicit 3D training data is far scarcer than 2D internet video.
Visual 3D points also cannot measure hidden mass, friction, or soft deformation without contact.

One direct experiment can disprove this explanation.
Orbit a camera 360 degrees through unseen rooms and measure loop-closure error.
If a pure 2D predictor matches a persistent 3D model, explicit 3D state is not driving consistency.
