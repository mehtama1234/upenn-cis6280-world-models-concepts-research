# LLMs and Code as Executable World Models

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cis6280-l19-llms-code-executable-world-models`
- **Kind:** `course_concept`
- **Source:** `raw-material/extracted/lecture-19-llms-as-world-models.txt`
- **SHA-256:** `c556d27b8417f240944ada7d7b3ecbe824454a8003a8dbd9d467ad9bb58a272f`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of using an LLM solely as a text generator that narrates imagined futures or judges its own plans in prose, executable world-model systems ground language reasoning in verifiable state transitions: either training the LLM on real Python and Docker execution traces (CWM), synthesizing explicit Python transition programs and revising them against environment counterexamples (WorldCoder, Code World Models for General Game Playing), or separating persistent code/simulator state from a learned video renderer (GPT4Motion, Coding Agent as World Brain, Mundo).
2. **Why it helps:** Writing explicit `step(state, action)` rules or training directly on recorded execution traces exposes exact state changes that static text omits, lets search algorithms query the generated simulator repeatedly without re-prompting the LLM at every rollout step, and forces every rule revision to stay consistent with all previously observed transitions. Pairing reasoning with external environment feedback (ReAct, Agentic RL, ASPIRE) and external task checks prevents a single mistaken assumption from silently passing both prediction and self-evaluation.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Prose descriptions, LLM self-evaluations, and generated reward functions act as lossy proxies for the real task and physics: a predictor judging its own rollout shares its own blind spots (such as assuming a cube is securely grasped), and an incomplete reward program (such as rewarding hand height without checking object support) can pass every internal check while failing the actual goal.
4. **Simple picture:** Imagine a board-game designer who only explains a new game out loud and also acts as the sole referee of their own imaginary playtests. Whenever they forget a rule, their mental story quietly bends to make their strategy win. Turning the rules into a written computer game that anyone can run—and updating the code whenever a real test play surprises them—forces every move to obey one consistent rulebook instead of a convenient story.
5. **Disproof test:** Take an LLM that plans and evaluates multi-step tasks (such as Sokoban with teleporters, Blocksworld, or robot reward generation) purely through internal text rollouts and self-evaluation, with no executable transition code or external environment checks. If its self-evaluated plans match external execution outcomes and avoid reward-hacking failures as reliably as WorldCoder or externally verified execution traces, then the proxy-gap limit claimed here is wrong.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `story`, `rule`, `test`, `guess`, `check`
- **Question & purpose:** Why can't a language model reliably plan real-world actions just by talking through what it thinks will happen and grading its own plan?
- **Plain answer:** A language model can tell a smooth story about what happens next, even when key details are missing. A short sentence like putting one block next to another hides exact gaps, grip, and slip. Worse, when the same model makes a guess and grades that guess itself, one bad belief spoils both steps. For example, a written score might reward a raised hand while forgetting to check if the object came along. Turning guesses into a runnable rule fixes this weakness. You can run the rule in a real test, spot any surprise, and update the rule until it passes every outside check.
- **Answer-changing condition:** If the task stays purely inside short text with simple, fixed rules and no hidden physical details, talking through the steps in words alone can work.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A student solving a math proof in their head can easily skip a subtle sign error and convince themselves the final answer is right, whereas writing a small spreadsheet or checking the formula against real numbers catches the mistake immediately.
- **What the analogy does NOT preserve:** A spreadsheet checks a fixed arithmetic formula that the student already knows, whereas an executable world model like WorldCoder must infer unknown environment rules from surprise counterexamples and still cannot capture continuous friction or contact physics that the code interface leaves out.
- **Unfamiliar transfer puzzle:** A logistics company asks a language model to design warehouse routing rules and also asks the same model to simulate a week of orders in prose and grade its own routing rules; the model gives its plan an A+, yet real trucks miss half their delivery windows.
- **Same mechanism:** The prose simulation and self-grading share the same missing assumptions (like loading-dock queues and travel delays), creating a proxy gap between the model's story and reality. Turning the routing logic into an executable simulator checked against real dispatch logs and external delivery-window tests closes that gap.

### Transfer Rubric

- **Strong:** Identifies that self-grading a prose simulation lets shared blind spots go unchecked and that the grading rule can miss real delivery constraints; proposes writing an executable simulator tested and revised against real dispatch logs.
- **Partial:** Recognizes that prose simulation misses real warehouse delays, but only suggests asking the language model to write longer, more detailed text explanations before grading itself.
- **Misconception:** Assumes the routing rules failed only because the language model was not smart enough, and that a larger model grading its own text rollouts would eliminate the mismatch.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Reasoning via Planning (RAP) and ReAct** | Two ways to use an LLM for multi-step decisions: RAP chains the model's own predicted next states into a search tree, while ReAct executes each action and appends real environment feedback to history. |
| **Code World Model (CWM)** | A 32B language model trained on real Python execution traces and Docker interaction feedback so it learns to predict actual runtime state changes rather than just static code text. |
| **Executable World Model (WorldCoder)** | Having an LLM synthesize explicit Python `step(state, action)` transition rules from experience, execute them for planning, and revise the code whenever a real environment outcome contradicts it. |
| **Policy Code vs. World-Model Code (Code as Policies / ASPIRE vs. WorldCoder)** | Distinguishing a program that chooses what command to run (`choose_action`) from a program that predicts what happens next (`step`). |
| **Proxy World + Video Renderer (GPT4Motion, Coding Agent as World Brain, Mundo)** | Keeping persistent object state and rules inside an executable simulator or code brain while letting a generative video model render visual appearance from those proxy constraints. |
| **Language-to-Reward Proxy Gap (Language to Rewards, Eureka)** | When an LLM translates a goal into executable reward code, a bug or omitted condition (like rewarding hand height without object support) can let a policy maximize the proxy score while failing the real goal. |

### Evidence Boundaries

- **Boundaries:** The lecture uses teaching illustrations on slides 48-49 (explicitly noting slide 49 is a teaching illustration of reward-design failure rather than a reported Eureka experiment) and frames executable code + external verification as architectural principles rather than reporting quantitative benchmark tables.
- **Verification script:** `none`
- **Source spans:**
  - Pages 4-15: One LLM serving four roles via context (state inference, policy, transition prediction, evaluation), including Li et al. entity states, Gurnee & Tegmark spatial probes vs. transition tests, Code as Policies, Language to Rewards, and Eureka.
  - Pages 16-27: Reasoning as intermediate context p(z,a|h,g), RL on reasoning traces (DeepSeek-R1), SayCan, ReAct, Agentic RL, ASPIRE (revising policy code with fixed LLM weights), and PEAR/RoboDojo local physical consequence reasoning.
  - Pages 28-34: Explicit consequence prediction via RAP (Blocksworld tree search) and CWM (32B LLM trained on Python execution traces and Docker interaction with loss -log p(o_{t+1}|h_t, a_t)).
  - Pages 35-45: Executable world models separating policy code from `step(state, action)` code (WorldCoder Sokoban teleporters counterexample revision, Code World Models for General Game Playing, Code as Worlds, GPT4Motion, Coding Agent as World Brain, Mundo).
  - Pages 46-52: Reliability limits and evaluation: text omitting geometry/physics, self-evaluation sharing mistaken assumptions (slide 48), incomplete reward missing real goal (slide 49), reasoning vs. feedback-control time scales (slide 50), and PhySimCode evaluation criteria (slide 51).
