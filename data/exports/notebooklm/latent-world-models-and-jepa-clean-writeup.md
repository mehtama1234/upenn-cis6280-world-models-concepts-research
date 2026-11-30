# Why Predicting Scene Summaries Beats Predicting Every Pixel — Clean Companion Writeup

> **Domain:** `upenn-cis6280-world-models-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does trying to predict every dot of a video often make a robot worse at planning its next move?

A camera view is full of shifting noise like shadows and background flicker that your move cannot control. Predicting every dot wastes model focus on that noise instead of the small object you touch. Predicting a compact scene summary keeps focus on controllable motion while extra balance rules block a lazy blank summary shortcut. This advantage flips if the summary accidentally throws away a tiny contact edge needed for the task.

## 2. 5-Rung Why-Ladder
1. **What changed:** Instead of decoding predicted future frames back into raw pixels, joint-embedding predictive world models (JEPA, V-JEPA 2-AC, DINO-WM, LeWorldModel) and RSSM/Dreamer architectures predict compact latent states directly, guarded by EMA teachers or variance-covariance/SIGReg anti-collapse penalties.
2. **Why it helps:** In visual manipulation tasks like PushT, raw pixel MSE weights high-variance background clutter up to 90x more than small contact regions; predicting in latent space drops uncontrollable pixel variance and lets planning or imagined actor-critic training focus on controllable dynamics.
3. **Why that matters:** Raw pixel reconstruction is a misaligned proxy for control (incentive_or_proxy_gap): finite model capacity spent predicting shifting shadows starves the exact contact states that determine task success.
4. **Simple picture:** Picture a coach planning a soccer play with colored magnets on a whiteboard instead of painting every blade of grass and fan in the stadium: keeping only player positions lets the team test ten plays in one minute.
5. **What would disprove it:** If adding high-variance random background flicker degrades an action-conditioned JEPA planner just as sharply as an equal-capacity pixel-reconstruction planner, then latent prediction is not filtering out uncontrollable pixel variance.

## 3. Analogy & Where It Breaks
- **Familiar example:** Using a clean subway diagram rather than a satellite photo to plan a cross-town commute.
- **Where it breaks:** A human designer hand-picks which stations belong on a subway map, whereas a learned latent predictor must discover useful features automatically while actively preventing constant-output collapse and planner exploitation.

## 4. Active-Recall Transfer Check
- **Scenario:** A warehouse camera watches a robotic arm sort small bolts under flickering skylights and moving forklift shadows. Team A trains a full-video pixel predictor; Team B trains an action-conditioned latent predictor with anti-collapse guards.
- **Question:** *Which team handles skylight flicker without starving bolt-contact accuracy, and what new failure mode must Team B monitor?*
- **Strong answer:** Selects Team B because pixel MSE wastes capacity on uncontrollable skylight flicker (proxy gap), while warning that Team B must guard against representation collapse and verify tiny bolt edges are preserved.
- **Common misconception:** Claims Team A is always safer because predicting every pixel preserves all visual detail.
