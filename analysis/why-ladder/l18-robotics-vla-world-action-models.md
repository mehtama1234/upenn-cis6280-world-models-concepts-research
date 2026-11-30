# World Models for Robotics II: VLAs and World Action Models

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l18-robotics-vla-world-action-models`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-18-world-models-for-robotics-ii.txt`
- **SHA-256:** `56511ee4961caaab5211975c1b14c9509061a70b5689a3ac502c1cddb4cc4f17`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Vision-Language-Action (VLA) policies (RT-2, OpenVLA, pi_0, pi_0.5, pi_0.7, GR00T N1.5) map camera views and language directly to action tokens or flow-matched action chunks, while World-Action Models (VERA, DreamZero, Dream-1, UWM, LingBot-VA, Fast-WAM) expand the target to jointly model future visual outcomes and actions p(a_t, o_{t+1} | o_t, g_t)—with Fast-WAM decoupling training from deployment so the policy learns from future video targets during training but skips future-video denoising at run time.
2. **Why it helps:** Supervising a policy on paired future observations or features teaches its shared representation what physical changes follow each command and lets unified models like UWM and DreamDojo reuse action-free human or robot videos during training. Blocking action tokens from reading future-video tokens (as in Fast-WAM) or overlapping prediction with motor execution (as in LingBot-VA) eliminates the extra denoising wait before each robot move, cutting chunk latency from 810 ms to 190 ms on the authors' towel-folding setup while keeping the representation gains of video supervision.
3. **Why that matters (`waiting_or_movement` limit):** While a robot waits for a video world model to denoise detailed future frames, the physical world keeps moving and contact geometry can change before the command arrives. Separating training-time video supervision from deployment-time action generation directly removes that decision-time waiting bottleneck without paying to synthesize unnecessary pixel detail at every control step.
4. **Simple picture:** Imagine a chef training an apprentice by watching cooking videos together and pausing to guess what the pan will look like after each stir. During real dinner service, though, the apprentice cannot stop for ten seconds before every stir to sketch a full-color painting of the pan—the garlic would burn while they draw. The apprentice keeps the instincts learned from studying videos during training, and at service time simply glances at the pan and moves the spoon right away.
5. **Disproof test:** Compare a Fast-WAM policy (video loss during training, direct action output at 190 ms) against an imagine-then-act WAM (denoising full future video at 810 ms) on dynamic manipulation tasks under the same wall-clock decision-time budget. If generating full future video frames before every action chunk yields higher task success and contact recovery despite the added wait time—and beats lighter 3D-point (PointWorld) or latent-feature (V-JEPA 2-AC) predictors at the same budget—then the waiting-time bottleneck claimed here is overstated.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `movie`, `move`, `wait`, `practice`, `live`
- **Question & purpose:** If predicting future video helps a robot learn what its moves do, why shouldn't the robot always dream up a full movie before every single move?
- **Plain answer:** Watching how a scene changes after a push gives a robot rich clues during practice. It learns whether a block actually lifts when the fingers close or slips back onto the table. The catch is that drawing a full future movie takes time. While the robot sits still to wait for that movie to finish, real objects can slide or tip over. Newer robot designs split practice from live control. During practice, the robot learns from both the move and the next video frames. During live control, it skips drawing the movie and outputs the next move right away.
- **Answer-changing condition:** If the scene stays completely still while the robot pauses to think, waiting for a visual plan can pay off. That holds when checking the movie prevents costly mistakes a fast reflex would miss.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A tennis player studies slow-motion match videos during practice to learn how different swings curve the ball, but during a live match they react directly to the incoming ball rather than mentally replaying a full slow-motion clip before every swing.
- **What the analogy does NOT preserve:** A human player cannot cleanly switch off mental imagery by masking one layer of neurons, whereas a model like Fast-WAM structurally blocks the action stream from reading future-video tokens so video generation can be dropped cleanly at run time.
- **Unfamiliar transfer puzzle:** An autonomous warehouse forklift team adds a high-resolution video predictor to their steering model; during offline training it helps the model recognize pallet shifts, but on the live warehouse floor the forklift now brakes late and bumps racks.
- **Same mechanism:** Just like imagine-then-act manipulation models that jump from 190 ms to 810 ms per chunk, generating high-resolution future frames on the live floor introduces a waiting bottleneck while the forklift is moving. Keeping video prediction as a training-only objective (or predicting compact 3D points/features instead of full pixels) removes the live delay.

### Transfer Rubric

- **Strong:** Identifies that live video generation adds decision-time wait while the forklift keeps moving, and proposes decoupling training from deployment (keep future-video supervision in training, skip pixel generation at run time) or switching to compact 3D/feature predictions.
- **Partial:** Notices that the video predictor is too slow for the live forklift, but suggests dropping video data completely from training instead of keeping it as a training-only learning signal.
- **Misconception:** Assumes the late braking means the video predictor needs higher resolution or longer predicted clips to see the racks more clearly.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Vision-Language-Action Policy (VLA: RT-2, OpenVLA, pi_0, pi_0.5, GR00T N1.5)** | A robot policy pi_theta(A | o_t, g_t) that maps camera views and language instructions directly into discrete action tokens or flow-matched continuous action chunks. |
| **World-Action Model (WAM: DreamZero, Dream-1, LingBot-VA)** | A model that jointly learns actions and their visual outcomes p_theta(a_{t:t+H-1}, o_{t+1:t+H} | o_t, g_t) so demonstrations supervise both what the robot did and what changed on camera. |
| **Unified World Model (UWM)** | A single diffusion model with independent noise clocks for actions and video, allowing one set of weights to run as forward dynamics, inverse dynamics, a policy, or an action-free video predictor. |
| **Inverse Dynamics from Visual Plans (VERA)** | Generating a target future video first and then using a robot-specific inverse model (such as a learned pixel-to-action Jacobian) to infer the commands that realize that motion. |
| **Fast-WAM (Decoupled Video Training, Direct Action Inference)** | Training jointly on future video and actions while blocking the action head from reading future-video tokens, so deployment skips video denoising and runs at 190 ms instead of 810 ms. |
| **Latent Feature World Models (DINO-WM, V-JEPA 2-AC)** | Forward models that predict compact visual feature grids instead of raw pixels, letting a planner score candidate commands by feature distance to a goal image. |

### Evidence Boundaries

- **Boundaries:** The 190 ms vs. 810 ms latency numbers come specifically from Fast-WAM's towel-folding setup (slide 59), and the controlled video-loss ablation (slide 55) is reported specifically on RoboTwin 2.0 where gains were inconsistent under visual shifts; the lecture frames video generation at deployment as an open decision-time budget trade-off rather than a universal win.
- **Verification script:** `none`
- **Source spans:**
  - Pages 3-18: VLA progression from discrete action tokens (RT-2, OpenVLA 7B on 970,000 Open X-Embodiment episodes) to continuous flow-matching action chunks (pi_0, pi_0.5 subtask prediction, pi_0.7 goal images, GR00T N1.5 with FLARE future-feature loss).
  - Pages 19-28: Forward world models vs. WAMs (pi_WAM marginalizing over o_{t+1}) and VERA visual planning + inverse dynamics via learned pixel-action Jacobian.
  - Pages 29-38: Joint video-action models (DreamZero, Dream-1 cross-embodiment IK, and UWM independent diffusion clocks supporting 4 inference modes and action-free video training).
  - Pages 39-53: Video simulators for evaluation and data generation (DreamDojo checkpoint scoring, DreamGen synthetic demos) compared with 3D-point (PointWorld, PointWAM) and latent-feature (DINO-WM, V-JEPA 2-AC) planners.
  - Pages 54-63: Fast-WAM (190 ms direct action chunk vs. 810 ms imagine-then-act on towel folding), RoboTwin 2.0 controlled ablation (helps on familiar clean tasks, inconsistent under visual changes), LingBot-VA overlapped execution, and the training-vs-deployment distinction.
