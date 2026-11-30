# World Models: Learning an Internal Simulator to Act and Reason

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l01-world-models-overview`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-01-world-models-overview.txt`
- **SHA-256:** `6dfaecd7ec96dd1a2408e7d245c205f9ef96b026ac6bcbeb580b490a7a0e372e`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of mapping the current scene directly to a fixed reaction through fast trial-and-error feedback (as in Rodney Brooks's reactive robots), a world model separates predicting action consequences from choosing actions, linking learned state representation, action-conditioned future prediction, and closed-loop interaction.
2. **Why it helps:** Separating consequence prediction from action selection lets an agent test candidate moves internally before touching the world, reusing learned physical cause-and-effect when a goal or constraint changes instead of relearning a brand-new response for every scene-goal-constraint combination.
3. **Why that matters (`feedback_or_delay` limit):** In physical tasks like grabbing a cup behind a block tower, real-world feedback arrives only after contact and collapse; once the tower falls, feedback can inform a later attempt but cannot undo the damage of the current one.
4. **Simple picture:** Before reaching across a crowded table for a mug behind a tall stack of glasses, you picture your arm bumping the stack and decide to slide the glasses aside first instead of waiting to hear shattering glass.
5. **Disproof test:** Place an agent in novel arrangements of familiar objects where the goal or safety constraint changes on every trial and mistakes are irreversible; if a purely reactive controller with no internal consequence prediction matches the world-model agent's first-attempt success without extra physical trials, the explanation fails.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `picture`, `consequence`, `rehearse`, `feedback`, `mistake`
- **Question & purpose:** Why does a robot or software helper need an inner picture of what happens next instead of just reacting to what it sees right now?
- **Plain answer:** Reacting only to what you see right now works when a mistake is cheap and feedback comes back right away. In the real world, feedback often arrives too late. By the time a robot feels a block tower tip over, the crash has already happened. An inner model builds a working picture of the scene from past and present views. It uses that picture to rehearse each possible move and check its consequence before acting. When the goal changes, the helper keeps its picture of cause and effect and simply picks a new move.
- **Answer-changing condition:** If the task never changes, feedback arrives instantly, and every mistake can be undone for free, fast reaction without inner rehearsal is enough.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A chess player does not need to physically move a queen onto a threatened square and lose it just to learn the move is bad; the player keeps a mental picture of the board, rehearses candidate moves ahead of time, and updates the picture after the opponent replies.
- **What the analogy does NOT preserve:** In chess, the entire board state is fully visible and every rule is exact and deterministic, whereas a physical world model faces hidden motion, blocked camera views, and uncertain outcomes where the same push can leave a tower standing or knock it left or right.
- **Unfamiliar transfer puzzle:** A warehouse drone must carry a fragile crate through a newly rearranged aisle where a hanging cable blocks the usual path. Should engineers rely on a fast reactive reflex trained on old aisles, or give the drone an inner model that predicts what happens if it flies under, around, or nudges the cable?
- **Same mechanism:** Just like the cup-and-tower task, real contact with the cable gives feedback only after the crate is snagged or dropped, so anticipating consequences before committing removes the delayed-feedback bottleneck.

### Transfer Rubric

- **Strong:** Explains that the rearranged aisle creates a new scene-constraint combination where physical feedback arrives only after an irreversible snag, so predicting action consequences before moving lets the drone reuse known cause-and-effect safely.
- **Partial:** Recommends using a simulator or planning ahead for safety, but does not explain that delayed, irreversible feedback is what breaks a purely reactive reflex when constraints change.
- **Misconception:** Claims a world model is always needed simply because it copies every visual pixel of the warehouse, ignoring that fast reactive control already suffices when tasks repeat and errors are cheap to undo.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **World model** | An internal system that represents the current world and predicts how it may change, including the consequences of an agent's actions. |
| **Representation** | The working summary carried forward from camera frames and past history that keeps details affecting future outcomes (like block support) while ignoring irrelevant ones (like block color). |
| **Action-conditioned prediction** | Answering what may happen next if the agent takes a specific candidate action, rather than merely watching the world unfold passively. |
| **Rollout** | One multi-step imagined sequence generated by feeding a model's own predicted step back in as the next input, where an early error can compound into later steps. |
| **Closed-loop interaction** | The cycle of predicting a consequence, executing an action, observing real evidence that confirms or contradicts the proposal, and updating the current state before choosing again. |

### Evidence Boundaries

- **Boundaries:** The lecture establishes the conceptual definition, three organizing threads (representation, prediction, interaction), and motivating examples across digital, robotic, weather, and biological domains; it does not yet derive the mathematical equations for probabilistic transitions, rigid-body contact physics, or Bayesian filtering (deferred to Lectures 2-4).
- **Verification script:** `none`
- **Source spans:**
  - Pages 8-9: Contrast between digital agents (OpenAI Codex: legible state, explicit tools, fast tests, reversible edits) and physical robots (V-JEPA 2: partial views, contact, delay, real consequences).
  - Pages 10-15: Five foundational hypotheses (Sutskever on prediction as compression, Malik on embodied experience missing from web text, Sutton on learning from action consequences, Fei-Fei Li on 3D spatial structure, LeCun on abstract prediction via the bottle-drop test).
  - Pages 17-24: Definition of world modeling, Rodney Brooks's reactive robot boundary (observe -> react -> observe again when feedback is rapid and cheap), and the cup-and-tower irreversible feedback failure (reach -> contact -> collapse -> feedback).
  - Pages 25-45: The three recurring course threads — Representation (history + task-relevant support vs color), Prediction (action-conditioned generative futures, Ha & Schmidhuber 2018 rollout drift, horizon length), and Interaction (immediate episode belief update vs learning better consequences across experience).
  - Pages 47-52: Six application domains — Genie 3 (interactive video world), Marble (persistent editable 3D world), GAIA-4 (action-conditioned driving counterfactuals), GraphCast (10-day global weather in <1 min), AIDO Cell 1.0 (virtual cell perturbation), and DayDreamer (imagined robot practice).
