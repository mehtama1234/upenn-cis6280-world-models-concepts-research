# Why Tracking Real 3D Points Stops Rooms From Warping When You Turn Around — Clean Companion Writeup

> **Domain:** `upenn-cis6280-world-models-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why do 2D video simulators often change a room's furniture when the camera spins full circle and looks back?

A flat 2D picture only guesses how pixels shift from one camera view to the next, with no solid anchor underneath. When you turn all the way around, hidden furniture leaves memory and small pixel slips keep the room from matching where you started. Storing explicit 3D points gives every object a fixed spatial anchor so turning back always projects the same scene. This geometric anchor still struggles when soft objects deform or when hidden weight cannot be seen from outside.

## 2. 5-Rung Why-Ladder
1. **What changed:** Instead of predicting future worlds solely as 2D pixel frames, 3D and 4D spatial world models separate persistent 3D/4D world geometry (pointmaps, 3D Gaussian splats, persistent 4D point tracks as in PointWorld and Marble) from camera projection.
2. **Why it helps:** Re-projecting persistent 3D coordinates through the exact camera pose enforces multi-view geometric consistency and loop closure automatically, while PointWorld places scene points and robot forward-kinematics points in one shared 3D frame with movement-weighted loss.
3. **Why that matters:** Physical space obeys rigid 3D geometric boundary constraints (boundary_constraint): 2D pixel predictors accumulate unanchored reprojection drift across full camera orbits and occlusions.
4. **Simple picture:** Picture building a LEGO model of a room on a turntable versus redrawing the room on a fresh sheet of paper every time you take one step sideways: the LEGO model looks consistent from every angle, while freehand redraws drift by the time you walk around the table.
5. **What would disprove it:** If a pure 2D frame-by-frame video predictor maintains identical 360-degree camera loop-closure reprojection error to a persistent 3D point-world model across unseen rooms, then explicit 3D spatial state is not driving multi-view consistency.

## 3. Analogy & Where It Breaks
- **Familiar example:** Walking around a real statue in a museum versus flipping through hand-drawn sketches where the artist forgets what the front looked like by the time they draw the back.
- **Where it breaks:** A solid museum statue never moves or deforms, whereas dynamic 4D world models like PointWorld must update moving, occluded, and manipulated 3D points accurately in response to robot actions.

## 4. Active-Recall Transfer Check
- **Scenario:** An indoor inspection drone orbits a boiler room 360 degrees to map pipe valves using a 2D autoregressive frame predictor. When the camera returns to the doorway, the main shutoff valve has shifted two feet to the left.
- **Question:** *Why did the doorway valve shift during the 360-degree orbit, and what representation change fixes loop closure?*
- **Strong answer:** Explains that 2D frame-by-frame prediction accumulates unanchored pixel drift once the doorway leaves the context window (violating 3D geometric boundary constraints), and recommends maintaining explicit persistent 3D points/3DGS projected by camera pose.
- **Common misconception:** Assumes increasing 2D camera resolution or frame rate will eliminate 360-degree loop-closure drift.
