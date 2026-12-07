# upenn-cis6280-world-models-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 51

## Source: `raw-material/course-homepage.html`

CIS 6280 · World Models CIS 6280 Schedule Resources Coursework Staff Logistics University of Pennsylvania · Fall 2026 World Models This course introduces world models—learned representations and predictors of environment dynamics for perception, planning, and decision making. We study how they support control and reasoning across reinforcement learning, video and 3D, multimodal agents, and robotics. Instructor Jiatao Gu ↗ Time Tuesdays &amp; Thursdays · 12:00–1:29 PM Room AGH 105A &amp; 105B ↗ Instructor office hours Thursdays · 4:30–5:30 PM · AGH 423 Section 001 · CRN 90075 What is next Next class World Models: An Overview Aug 25 · Class 1 ↓ Next deadline Assignment 1 due Sep 24 ↓ Course staff Meet the instructional team. Instructor office hours are Thursdays, 4:30–5:30 PM in AGH 423. TA office hours: Please see Ed Discussion for schedules, locations, and online meeting links. Instructor Jiatao Gu ↗ Teaching assistant Mutian Tong ↗ Teaching assistant Yong-Hyun Park ↗ Teaching assistant Enxin Song ↗ Teaching assistant Xinyue Ai ↗ Tentative Schedule 19 scheduled lectures, two special-topic sessions, one invited lecture, one final project presentation, and one final exam, plus five confirmed no-class dates and one tentative cancellation, following the Penn academic calendar . Assignment and project deadlines are collected under Coursework . Slides and readings appear here as the semester goes on. Representation, prediction, and interaction are recurring themes, not sequential phases. Later application units—including 3D and robotics—bring these questions back together. Download course calendar (.ics) ↓ Date TBD · Evaluating World Models: Utility, Robustness, and Open Problems Latent World Models L 3 –L 10 Generative &amp; Video Models L 11 –L 14 Spatial &amp; Physical Models L 15 –L 16 Robotics &amp; Agents L 17 –L 19 Aug 25 01 World Models: An Overview Observation, state, transition, memory, action, prediction, simulation, planning, and reasoning. Interactive HTML ⤢ Slides (PDF) ↗ Lecture 1 Aug 27 02 World Models: History, Foundations, and Probabilistic Formulation Trajectory distributions, latent state, partial observability, and one-step versus rollout objectives. Interactive HTML ⤢ Slides (PDF) ↗ World Models · MBRL History ↗ Lecture 2 Sep 01 03 Environments, Simulators, and Rollouts Environment interfaces, known transition rules, reset and step, observations, actions, feedback, and trajectory collection. Interactive HTML ⤢ Slides (PDF) ↗ Gymnasium · Basic Usage ↗ Lecture 3 Sep 03 04 State-Space Models Transition and emission models, filtering, smoothing, observability, and belief-state inference. Interactive HTML ⤢ Slides (PDF) ↗ Handwritten Notes (PDF) ↗ Kalman Filter Tracking ↗ Lecture 4 Sep 08 05 Self-supervised Representation Learning I What representations preserve, how probes test them, and how reconstruction, masked prediction, autoregressive prediction, and contrastive objectives shape features. Interactive HTML ⤢ Slides (PDF) ↗ Contrastive Representation Learning ↗ Lecture 5 Sep 10 06 Self-supervised Representation Learning II Joint-embedding prediction, target encoders, masked latent prediction, and action-conditioned extensions. Interactive HTML ⤢ Slides (PDF) ↗ Deep Dive into Yann LeCun’s JEPA ↗ Lecture 6 Sep 15 07 Latent-Variable and Adversarial Models Held virtually via Zoom. VAEs, the ELBO, posterior collapse, GANs, and explicit versus implicit generation. Interactive HTML ⤢ Slides (PDF) ↗ From Autoencoder to Beta-VAE (Lilian Weng) ↗ Tutorial on Variational Autoencoders (Carl Doersch) ↗ Lecture 7 Zoom Sep 17 — Tentative — No class Class is tentatively canceled due to urgent instructor travel. Confirmation will be posted on Canvas. Tentative Sep 22 08 Latent World Models Tentative format change: virtual via Zoom; the link will be posted on Canvas. Autoregressive prediction, history and action conditioning, training versus rollout, and the World Models (2018) system. Interactive HTML ⤢ Slides (PDF) ↗ Lecture 8 Zoom Tentative Sep 24 09 Planning and Control with World Models Held virtually via Zoom. Planning from LGSSMs to learned latent dynamics; MPC, CEM, MPPI, gradient-based action optimization, and planning limitations. Interactive HTML ⤢ Slides (PDF) ↗ Lecture 9 Zoom Sep 29 10 Policy and Value Learning with World Models L6–L9 revisit: representation learning, latent prediction, LeWM, RSSM, and CEM, followed by an introduction to policy and value learning with Dreamer. Interactive HTML ⤢ Slides (PDF

## Source: `raw-material/extracted/lecture-01-world-models-overview.txt`

=== PAGE 1/63 ===
CIS 6280 · FALL 2026
WORLD MODELS
LECTURE 1
Jiatao Gu University of Pennsylvania · August 25, 2026
1 / 63

=== PAGE 2/63 ===
COURSE INFORMATION CIS 6280 · LECTURE 1
Course staff
Jiatao Gu
Instructor
Mutian Tong
Teaching Assistant
Yong-Hyun Park
Teaching Assistant
Enxin Song
Teaching Assistant
Xinyue Ai
Teaching Assistant
Office hours and the preferred contact channel will be posted on the course website.
2 / 63

=== PAGE 3/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
NOVEMBER 2025
I had an idea for a new course on generative models.
FROM THE COURSE PROPOSAL EMAIL
3 / 63

=== PAGE 4/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Then I found two excellent courses.
René's Deep Generative Models Fall 2025
 Pranam's Discrete Generative Models Fall 2026
4 / 63

=== PAGE 5/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Meanwhile, the same phrase was appearing everywhere.
WORLD MODELS.
Why not go straight there?
5 / 63

=== PAGE 6/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Then, near the start of this semester, I started looking for another
course on world models. for reference...
6 / 63

=== PAGE 7/63 ===
WHAT IS A
WORLD MODEL?
7 / 63

=== PAGE 8/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Digital agents already act in software.
Watch for four things: what is visible, what can be changed, what gives feedback, and what can be undone?
OpenAI Codex — an agent works inside a software project  · OpenAI · 2026 · 00:40–00:58
legible state explicit tools fast tests many reversible edits
Introducing the Codex app
8 / 63

=== PAGE 9/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Now shift to the physical world.
What must the robot anticipate before it moves?
A robot acts from a current scene toward a goal  · Meta AI · 2025 · official demo
partial views contact delay real consequences
V-JEPA 2
9 / 63

=== PAGE 10/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
What might prediction force a learner to discover?
HYPOTHESIS 1 / 5 · What must be inferred beyond the next token?
Ilya Sutskever — prediction as compression of an
underlying process  · NVIDIA GTC · 2023 · 21:10–22:25
Fireside Chat with Ilya Sutskever and Jensen Huang
10 / 63

=== PAGE 11/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
What is missing from data on the web?
HYPOTHESIS 2 / 5 · Which early experience is not digitized?
Jitendra Malik — web-scale language data misses
embodied childhood experience  · UC Berkeley · 2023 · 15:18–16:22
The Sensorimotor Road to Artificial Intelligence
11 / 63

=== PAGE 12/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
What can interaction teach that text alone cannot?
HYPOTHESIS 3 / 5 · Where does evidence about action consequences come from?
Richard Sutton — learning from the consequences of
action  · Dwarkesh Podcast · 2025 · 02:09–03:19
Richard Sutton: Father of RL Thinks LLMs Are a Dead End
12 / 63

=== PAGE 13/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
For physical interaction, what structure must be preserved?
HYPOTHESIS 4 / 5 · Which relations do you use before the glass falls?
Fei-Fei Li — geometry, 3D relations, prediction, and the
urge to act  · TED · 2024 · 05:54–06:31
With Spatial Intelligence, AI Will Understand the Real World
13 / 63

=== PAGE 14/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Before the bottle lands, what do you already predict?
HYPOTHESIS 5 / 5 · Choose one consequence. What did you not need to predict?
Yann LeCun — the bottle-drop test  · RAISE Summit · 2026 · 03:42–04:22
Fireside Chat with Yann LeCun
14 / 63

=== PAGE 15/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Five claims. One question.
Ilya Prediction may reveal the process behind data.
Jitendra Web data omits much embodied experience.
Richard Interaction reveals what actions actually do.
Fei-Fei Physical action depends on spatial structure.
Yann Useful prediction need not reproduce every detail.
What lets an agent act beyond familiar situations?
15 / 63

=== PAGE 16/63 ===
WORLD MODELS CIS 6280 · LECTURE 1
Will this tower fall?
Pause first. Predict one outcome and name the visual relation you used.
Block-stack stability experiment — predict first, then
observe  · eLife · 2024
A stochastic world model on gravity for stability inference
16 / 63

=== PAGE 17/63 ===
WHY WORLD MODELS? CIS 6280 · LECTURE 1
the world available now
→
how it may change
World modeling is the ability to represent a world and predict
how it may change—including the consequences of interaction.
17 / 63

=== PAGE 18/63 ===
WHY WORLD MODELS? CIS 6280 · LECTURE 1
This robot succeeds by reacting—not by first predicting w

## Source: `raw-material/extracted/lecture-02-world-models-history-foundations-probabilistic-formulation.txt`

=== PAGE 1/81 ===
CIS 6280 · FALL 2026
WORLD MODELS
LECTURE 2
History · Foundations · Probabilistic Formulation
Jiatao Gu University of Pennsylvania · August 27, 2026
1

=== PAGE 2/81 ===
BEFORE CLASS ENROLLMENT
Course Capacity Will Be 70
We will increase the capacity from 49 to 70.
01
Still waiting to enroll?
Please wait for a seat to open as enrollment settles and some students
drop.
02
Planning to audit?
Email the TAs. They will collect your information and add you to Canvas
later.
ENROLL · Wait for an official seat.    AUDIT · Contact the TAs for Canvas access.
2

=== PAGE 3/81 ===
LECTURE 1 RECAP LAST TIME
Three Questions Organize This Course
Across very different worlds, the same three questions kept recurring.
01
Representation
What information must persist?
02
Prediction
What could happen next?
03
Interaction
What can the system change—and what
feedback returns?
TODAY · Where did the prediction question come from, and how do we state it precisely?
3

=== PAGE 4/81 ===
ONE IDEA · MANY LINEAGES
Modern World Models
Are a Convergence
Internal surrogates, predictive state, action–
consequence models, learned dynamics, and
imagination came from different fields.
World Models (2018) packaged the idea. It did not
invent it.
4

=== PAGE 5/81 ===
HISTORY 1943 → TODAY
History Roadmap —
What Each Field Added
Read this as a convergence, not one family tree.
Cognition internal surrogates and flexible representation
Control predictive state, feedback, and uncertainty
AI + system ID executable or learned transitions
Reinforcement
learning
planning and learning from imagination
Deep learning pixels, latent variables, and generative futures
Craik, 1943 · Open six-page excerpt ↗
5

=== PAGE 6/81 ===
INTERNAL MODELS 1943 · CRAIK
Internal Model —
Try Before Acting
Internal rehearsal can replace some costly trial
and error.
Craikʼs surrogate included external reality—and the organismʼs own
possible actions.
Kenneth Craik, first director of the MRC Applied Psychology Unit
1943–48 1948–60s 1960s–70s 1970s–90s 2000–14 2015–20 2020s
6

=== PAGE 7/81 ===
INTERNAL MODELS 1943 · CRAIK
Small-Scale Model — Preserve What Matters
A model is a selective surrogate—not a miniature photograph.
01
Situation
Retain the conditions that matter.
02
Possible action
Represent alternatives that could be
tried.
03
Consequence
Preserve differences that guide a
choice.
A bridge model keeps forces; a game model keeps legal moves. Neither needs every surface detail.
“Small-scale model” · Open p. 61 ↗
1943–48 1948–60s 1960s–70s 1970s–90s 2000–14 2015–20 2020s
7

=== PAGE 8/81 ===
INTERNAL MODELS 1948 · TOLMAN
Cognitive Map —
Find a New Route
Flexible behavior suggests more than a
memorized response chain.
Relational knowledge can be recombined when the familiar path is
blocked.
Sunburst maze: the familiar route is blocked
1943–48 1948–60s 1960s–70s 1970s–90s 2000–14 2015–20 2020s
8

=== PAGE 9/81 ===
INTERNAL MODELS 1930 EXPERIMENT · REVISITED 1948
Latent Learning — Knowledge Before Reward
Learning ≠ current performance
Reward changed what behavior revealed; useful maze knowledge was
likely acquired earlier.
HRreward from start  · HNRno reward  · HNR–Rreward from Day 11
1 · EXPLORE
No food reward for ten days
The delayed-reward group runs the same maze, but its error curve
remains high.
2 · REWARD ARRIVES
Food appears on Day 11
The rats discover food only after completing that dayʼs run.
3 · LEARNING BECOMES VISIBLE
Errors collapse on Day 12
Performance rapidly approaches the group rewarded from the start.
CLASSIC DELAYED-REWARD RESULT
Food first found
at the end of Day 11
1943–48 1948–60s 1960s–70s 1970s–90s 2000–14 2015–20 2020s
9

=== PAGE 10/81 ===
INTERNAL MODELS 1943–48 · TAKEAWAY
The First Era Contributed Purpose + Representation
PURPOSE
Rehearse before acting
Use an internal surrogate to compare alternatives without
trying every one in the world.
REPRESENTATION
Keep useful structure
Preserve relationships that support flexible
prediction and behavior—not every visible detail.
A world model is judged by what it enables, not by how literally it copies the world.
1943–48 1948–60s 1960s–70s 1970s–90s 2000–14 2015–20 2020s
10

=== PAGE 11/81 ===
CYBERNETICS · FEEDBACK & STATE 1948 · NORBERT WIENER
Cybernetics — Control
in a Feedback Loop
Act, measure what happened, correct the next
action, and repeat.
Wiener put communication and control in animals and machines into
one shared language of feedback.
Wiener · Cybernetics · 
Open Chapter IV ↗
1943–48 1948–60s

## Source: `raw-material/extracted/lecture-03-environments-simulators-rollouts.txt`

=== PAGE 1/64 ===
CIS 6280 · FALL 2026
WORLD MODELS
LECTURE 3
Environments · Simulators · Rollouts
PushT · LeWorldModel
Jiatao Gu University of Pennsylvania · September 1, 2026
1

=== PAGE 2/64 ===
LECTURE 2 REVIEW POSSIBLE FUTURES
What Could Happen Next?
History available now
What futures are plausible?
Several futures may fit the same history
Specify future actions to ask an action-conditioned question.
2

=== PAGE 3/64 ===
LECTURE 2 REVIEW PREDICTION QUERY
Four Choices Define a Future Query
history available now · hₜ future actions · aₜ:ₜ₊H₋₁
quantity to predict · Y
horizon · H future steps
p  Y  ∣ h  ,  a  
θ( t+1:t+H t t:t+H−1)
3

=== PAGE 4/64 ===
PUSHT PHYSICS BODIES AND ROLES
The Physical World in PushT
static boundary
fixed in the world
kinematic pusher
follows commanded motion
dynamic T-block
responds to contact
goal overlay
scores the task; no collision
A rigid body keeps its shape while the whole body translates and rotates.
4

=== PAGE 5/64 ===
LECTURE 2 REVIEW THE NEXT OBSERVATION
Where Does the Next Observation Come From?
o  
t
apply action
a  
t
?
action: move pusher right
contact moves + rotates the T
o  
t+1
Reality or a simulator must produce this transition.
5

=== PAGE 6/64 ===
OBSERVATION IS NOT STATE INSIDE THE SIMULATOR
The Simulator Advances State, Then Produces Pixels
COMPLETE INTERNAL SIMULATOR STATE
sₜ contains different bodies with different roles
Kinematic pusher position pₜ and velocity vₜ controller prescribes its motion
Dynamic T-block pose (xₜ, yₜ, φₜ), linear velocity, angular velocity ωₜ contact physics determines its response
render
/ sense
→
AGENT OBSERVATION
oₜ = pixels
Shows appearance, but may hide velocity and
body role.
physics: (sₜ, aₜ) → sₜ₊₁ observation: oₜ = render / sense(sₜ)
6

=== PAGE 7/64 ===
PUSHT ONE PHYSICAL EVENT
One Push in PushT
Watch the contact: why does the T both translate and rotate?
action → contact → pose change
7

=== PAGE 8/64 ===
MECHANICAL STATE POSE AND MOTION
Pose and Motion
pusher position
pusher velocity
T position + orientation
linear velocity
angular velocity
same pose now + different velocity → different next pose
For this simulator, sₜ stores both pose and motion.
8

=== PAGE 9/64 ===
DYNAMIC T-BLOCK TRANSLATION AND ROTATION
Translation and Rotation
force through the T center
force on T
linear acceleration
off-center force
force on T
linear + angular acceleration
Force changes the Tʼs linear motion; mass resists that change.
F = ma
Torque is the turning effect of force; rotational inertia resists
angular acceleration.
τ = Iα
9

=== PAGE 10/64 ===
FIRST CONTACT IMPULSE PREVIEW
Contact Transfers Motion
contact point
impulse J
r
Δv
Δω
J = F dt∫
Impulse is the contact force accumulated over a very short time.
Δv  =T J/m  T
Δω
 
=T (r × J)/I
 
T
J changes translation. An off-center impulse, with lever arm r, also
changes spin.
Rigid-body simulation compresses a short, deformable real contact
into an instantaneous impulse approximation.
10

=== PAGE 11/64 ===
GYMNASIUM BASICS BEFORE ENV.STEP
env Is an Object That Owns a World
import gymnasium as gym
class PushTEnv(gym.Env):
    def reset(self, *, seed=None, options=None):
        self.state = make_initial_state()
        return observe(self.state), {}
    def step(self, action):
        self.state = transition(self.state, action)
        obs = observe(self.state)
        return obs, reward(self.state), \
               False, False, {}
env = PushTEnv()
CLASS
PushTEnv(gym.Env)
Defines a world behind Gymnasiumʼs standard reset/step interface.
OWNED STATE
self.state
The environment object stores the world that actions will change.
INSTANCE
env = PushTEnv()
env.step(action) calls the step method on this particular world.
11

=== PAGE 12/64 ===
ONE COMPLETE TRANSITION THE MAP FOR TODAY
Inside One env.step(action)
STATE + ACTION
Describe the world
and choose a
push.
(s  , a  )t t →
TARGET
Convert the action
into a pusher
target.
p⋆ →
CONTROL
Repeatedly correct
the pusher motion.
a  
P D →
MOTION
integrate
Advance velocity
and position by dt.
→
CONTACT
detect
Find where the
pusher touches the
T.
→
RESPONSE
Update translation
and rotation.
J →
NEXT STATE
Return
observation,
reward, and
termination.
s  
t+1
PushT is our compact route through a full physics-simulation pipeline.
12

=== PAGE 13/64 ===
SIMULATION AS A MODEL SPECIFIED, EXECUTABLE, PREDICTIVE
A Physics Simulator Is a World Model
state + action + physical parameters → next state
s
 
=t+1 F
 
(s
 
, a
 
; θ)physics t t
Predictive: it answers what

## Source: `raw-material/extracted/lecture-04-lgssm-handwritten-notes.txt`

=== PAGE 1/3 ===
StateSpaceModel GoalofWorldModelwithSSM
Set St Set POetheheatieth hehistory
ode at toatt hidden
Plottthe.ae
POeilhe.ae PlottsSetiPSetihe.atdsttl
fplOealseeifpcseeilstael.pelhtdsedsey
readout transition belief
LGSSMLinearGaussianSSM
AtBothintegralsaretradableunderLGSSMandtheresultsarestillGaussian
1seeIseat NASetBatQ
pCoensett NCCSeel R
InfactifweassumewealreadyknowpSehe NMtI
then
pseeheat pseesehelpsitheldse
f NCAmetBatARAI NHI PlotthtattfromseepSealheatdata
NCCACPCTTR
To y s
Thenhowcanwecomputepesthe
I

=== PAGE 2/3 ===
dTheideaistoderivepSehe PSetiheel Ifthisispossible
wecanthenpropagateBothhavetobeGaussian
PSetihey PloetiSetipSetihe.ae AaThisisBayes
WhenPal2
NQalcsetqgy.pl
nottheintegral
da
expfIlsmeetPetesmeal expficoeCs Coenest
ILSNITESAI
dossme
0
PillsMell dossemen
MtttiICTROttCME
Let V Oet sc5 I
MenA pis KU www kpei
eme
IP 5Ks
Inthiscase wehavederivedthepropagationofStates
MePt
I
iiF Metinitku
Plt mm
o
PeelPKsk
t.fimnewobservation
Voe cicerro

=== PAGE 3/3 ===
AppendixI
MetriPCTR IME y
UOeti CtiOeel Chett Meetti
Ott ChettCPCTROttiCMea
ItCPCTR Ott Meti
RtCECTRCoenCMN
y.gg
men
tiffamana
AppendixI
PetCTRctpt
PetK CTRCtPtPast
CTRCEESTCTSt
orLEIERs
CTRY
Pet PetKCtP
Pet IKCpPKCP KPCTS
PetPKS

## Source: `raw-material/extracted/lecture-04-state-space-models.txt`

=== PAGE 1/56 ===
CIS 6280 · FALL 2026
WORLD MODELS
LECTURE 4
State-Space Models
Jiatao Gu University of Pennsylvania · September 3, 2026
1

=== PAGE 2/56 ===
COURSE LOGISTICS SEPTEMBER 3
Before We Begin: Three Course Updates
01
Ed Discussion is set up
Please let us know if you have any questions.
02
Final exam: last week of teaching
The final exam will be held during the final teaching week.
03
Assignment 1 release is delayed
The new release date is next Thursday, September 10 (09/10).
2

=== PAGE 3/56 ===
LECTURE 3 → LECTURE 4 SIMULATOR STATE · CAMERA OBSERVATION
A Simulator Makes the Hidden State Explicit
Pixels show outcomes.
Object pose and contact appear in .
Lecture 3 simulator · click to pause / resume
o  
t
The simulator carries more.
Pose, velocity, and physical parameters
determine what can happen next.
The step rule applies the action.
s  =t+1 F (s  ,a  )t t
Lecture 3 exposed . A learner may receive
only .
s
 
t
o  
t
3

=== PAGE 4/56 ===
RETURN TO LECTURE 2 CONTEXTUALIZED OBSERVATION
History and Representation
Predict future observations or other targets under a candidate action sequence.
p  (Y  ∣θ future h  ,a  )t future
h  =t (o  ,a  )0:t 0:t−1
z
 
=t E (o
 
; o
 
,a
 
)ϕ t <t <t
Contextualized representation:  represents the current observation using past context. Prediction may still need the sequence
.
z  
t
z
 
≤t
4

=== PAGE 5/56 ===
NOTATION STATE AND REPRESENTATION
Markov State and Contextualized Representation
MARKOV WORLD STATE
Given this state and the next action, the model can predict without earlier
states.
s  
t
CONTEXTUALIZED OBSERVATION
No Markov assumption. Prediction may still need earlier representations.
z  =t E  (o  ; o  ,a  )ϕ t <t <t
p(s  ∣t+1 s  ,a  ) =0:t 0:t p(s  ∣t+1 s  ,a  )t t
This Markov property concerns prediction when the state is known.
(z  ,a  )≤t <t
 state inference 
p(s
 
∣t z
 
,a
 
)≤t <t
Inferring an unknown state can still require history. The inference result describes uncertainty about .s  
t
5

=== PAGE 6/56 ===
STATE-SPACE MODEL A GENERATIVE PROCESS OVER TRAJECTORIES
An SSM Is a World Model with a Markov State
INITIALIZE AND OBSERVE
Start a trajectory
s  ∼0 p  (s  ), o  ∼θ 0 0 p  (o  ∣θ 0 s  )0
→
INTERVENE
Choose an action
a  
t
→
EVOLVE
Generate the next state
s  ∼t+1 p  (s  ∣θ t+1 s  ,a  )t t
→
OBSERVE
Generate evidence
o  ∼t+1 p  (o  ∣θ t+1 s  )t+1
THE MODEL
Three probability laws
Initial state, action-conditioned transition, and state-conditioned
observation.
FROM DATA
Estimate  from trajectories
Observed sequences constrain the dynamics, sensor model, and
uncertainty.
θ
6

=== PAGE 7/56 ===
A CLASSICAL STARTING POINT STATE · TRANSITION · UNCERTAINTY
Linear-Gaussian State-Space Models
LINEAR-GAUSSIAN STATE-SPACE MODEL · LGSSM
Continuous vector state
R. E. Kalman · Journal of Basic Engineering · March 1960
s  ∈t Rn
Linear transition and sensor
s  =t+1 As  +t Ba  +t ϵ  
t
s
o  =t Cs  +t ϵ  
t
o
Gaussian uncertainty
Initial state, process noise, and observation
noise.
Under these assumptions, prediction and correction have closed-form Gaussian updates. A mean and covariance represent the
full posterior.
7

=== PAGE 8/56 ===
OUR MAIN CASE LINEAR MAPS · GAUSSIAN UNCERTAINTY
The Linear-Gaussian State-Space Model
INITIAL-STATE ASSUMPTION
A Gaussian distribution over where the trajectory
begins.
s  ∼0 N (μ  ,P  )0 0
TRANSITION ASSUMPTION
: linear dynamics with Gaussian
process noise.
s  =t+1 As  +t Ba  +t ϵ  
t
s
ϵ  ∼t s N (0,Q)
OBSERVATION ASSUMPTION
: a linear sensor with Gaussian
noise.
o  =t Cs  +t ϵt o
ϵ  ∼t o N (0,R)
LGSSM independence:  and all process and observation noise terms are mutually independent; the noise is also independent
across time.
s  
0
8

=== PAGE 9/56 ===
A CONCRETE LGSSM ONE SPATIAL DIMENSION · TWO STATE VARIABLES
A 1D Example: Position, Velocity, and One Sensor
position p  
t
velocity v  
t
sensor returns o  
t
action a  
t
s  =t  , o  ∈[p  t v  
t
] t R, a  ∈t R
STATE
2D
position + velocity
OBSERVATION
scalar
noisy position
ACTION
scalar
acceleration-like input
Here  is an acceleration-like input over one model step—not Lecture 3's relative target command.a  
t
9

=== PAGE 10/56 ===
ONE PHYSICAL STORY STATE EVOLVES · SENSOR MEASURES
The Object Moves; the Sensor Measures Position
HOW THE STATE EVOLVES
Position accumulates velocity and action
p  =t+1 p  +t v  +t  a +2 1 t ϵ  t p
v  =t+1 v  +t a  +t ϵ  
t
v
WHAT THE SENSOR MEASURES
One noisy number: position
Velocity affects future positions, but it is not read directly by this sensor.
o

## Source: `raw-material/extracted/lecture-05-representation-learning-i.txt`

=== PAGE 1/59 ===
CIS 6280 · FALL 2026
WORLD MODELS
LECTURE 5
Representation Learning I
Jiatao Gu University of Pennsylvania · September 8, 2026

=== PAGE 2/59 ===
COURSE ANNOUNCEMENTS REPRESENTATION LEARNING I
This Week: Representation Learning
Today · Sep 8 Representation Learning I: data targets and view matching.
Thursday · Sep 10 Representation Learning II: teachers, feature targets, and distribution constraints.
Course materials Lecture pages and readings are linked from the course site.
CIS 6280 · Fall 2026 course schedule

=== PAGE 3/59 ===
WHY REPRESENTATIONS MATTER REPRESENTATION LEARNING I
A World Model Needs a Useful Description of the Scene
Blue: pusher. Gray: block. Green: target pose.
Object names
“A pusher and a T-shaped block.”
Spatial information
Where the pusher is. Where the block is.
How the block is turned.
What would you record to predict the result of the next push?
A useful description keeps the information the prediction needs.
CIS 6280 · PushT scene from the course materials; classroom comparison

=== PAGE 4/59 ===
REPRESENTATION REPRESENTATION LEARNING I
A Representation Expresses Information in a Chosen Form
Pixels
An array of RGB values.
Measured coordinates
Object pose and pusher position.
Learned features
Numbers produced by an encoder.
e = E  (o)ϕ
Learning the representation changes which relationships are easy to compute.
 · Goodfellow, Bengio & Courville · Deep Learning, Ch. 15Ha & Schmidhuber · World Models (2018)

=== PAGE 5/59 ===
REPRESENTATION AND STATE RECALL LECTURE 4
Observation Representations and Markov States
Representation 
Another form of observation information.
It can include history and motion.
No Markov assumption is required.
State 
The variable that evolves in the world model.
Given the current state and action, earlier states do not
change the next-state distribution.
L4 assumes this evolution is Markov.
z  
t
z  =t E  (o  ; o  , a  )ϕ t <t <t
s  
t
s  ∼t+1 p  (⋅ ∣θ s  , a  )t t
p(s  ∣t+1 s  , a  ) =0:t 0:t p(s  ∣t+1 s  , a  )t t
Using temporal context does not automatically make a representation a Markov state.
CIS 6280 · Lecture 4, “Markov State and Contextualized Representation” · course notation

=== PAGE 6/59 ===
REPRESENTATION REPRESENTATION LEARNING I
Coordinates Can Make a Simple Readout Work
Cartesian: (x, y) Polar: (r, θ)
The class information is unchanged; a threshold on radius becomes sufficient.
Goodfellow, Bengio & Courville · Deep Learning, Ch. 15

=== PAGE 7/59 ===
LINEAR PROBING REPRESENTATION LEARNING I
How Do We Test Whether a Representation Is Good?
Example: read the object's orientation
Image → frozen encoder → feature 
Frozen = encoder weights stay unchanged.
Train a linear probe
1. Fit: train only  on labeled images.
Minimize squared error to the known orientation target.
2. Test: predict angles in unseen scenes. Report angular error.
For classification, predict class scores and train with cross-entropy.
Compare encoders fairly: same labels, feature extraction, probe type, and test scenes.
e
 =y W e + b, y = (cos α, sin α)
W , b
A successful linear probe shows easy access. Failure does not prove the information is absent.
 · Orientation example: CIS 6280Chen et al. · SimCLR (2020), linear evaluation

=== PAGE 8/59 ===
REPRESENTATION REPRESENTATION LEARNING I
Global and Local Representations
Global
0.2 −0.7 …
One vector for the whole image.
Local
e1 e2 e3
e4 e5 e6
e7 e8 e9
One vector for each image region.
Local features keep their spatial arrangement and can use whole-image context.
 · Goodfellow, Bengio & Courville · Deep Learning, Ch. 15CIS 6280 · classroom construction; L3/L4 prerequisites

=== PAGE 9/59 ===
PROBING LOCAL FEATURES REPRESENTATION LEARNING I
Linear and Attention Probing Read Features Differently
Both freeze the encoder. Start from the same patch features .
Linear probing
Use fixed pooling, then a linear head.
0.25
e₁
0.25
e₂
0.25
e₃
0.25
e₄
Train: only the final .
Mean pooling is one choice. A fixed CLS feature is another.
Attention / attentive probing
Learn how to weight and combine patches.
0.10
e₁
0.60
e₂
0.20
e₃
0.10
e₄
Train: attention pooling + final head.
A learned query scores each patch. Weights depend on the input; vₖ are projected
features.
Illustrative weights, not measurements. Fit both probes with task labels. Test on the same held-out data.
e  , … , e  
1 K
 =y W   e  +( K 1 k ∑ k) b
W , b
 =y W  α  v  +(
k
∑ k k) b
Attentive probing learns a richer readout. Report the probe type when comparing scores.
 · Si

## Source: `raw-material/extracted/lecture-06-representation-learning-ii.txt`

=== PAGE 1/73 ===
CIS 6280 · FALL 2026
WORLD MODELS
LECTURE 6
Representation Learning II
Jiatao Gu University of Pennsylvania · September 10, 2026

=== PAGE 2/73 ===
L5 RECAP RECONSTRUCTION
L5 Recap: Representations and MAE
MAE: visible patches · reconstruction · original
A representation:  — another way to represent an
observation.
Learning: the training task rewards some information.
Testing: freeze the encoder; train a small readout.
Where we stopped: hide patches and predict their pixels.
Course announcements: Last class ended at MAE. Today begins with AIM.
z =f  (o)θ
Today: matching views and predicting learned feature targets.
 · He et al. · MAE (2022) CIS 6280 · Fall 2026 02 / 73

=== PAGE 3/73 ===
RECONSTRUCTION · GENERAL OBJECTIVE RECONSTRUCTION
Reconstruction-Based Learning
Corrupted input · reconstruction · original target
T: corrupt the input, e.g. hide patches or add noise.
E: encode the corrupted input into features.
D: reconstruct the original data from those features.
ℓ: compare the reconstruction with the original x.
For MAE, ℓ measures error only at the masked patches.
L  =rec ℓ(D(E(T (x))), x)
The encoder learns features that help recover information removed by T.
 · He et al. · MAE (2022) El-Nouby et al. · AIM (2024) 03 / 73

=== PAGE 4/73 ===
AIM · ORIGINAL PAPER FIGURE RECONSTRUCTION
AIM
Original AIM architecture: an image is a sequence of patches.
L  =AIM  ∥  (x  ) −
i∈scored
∑ x^i+1 ≤i x  ∥i+1 2
The image encoder must use visible context to predict the next patch.
El-Nouby et al. · AIM (2024) 04 / 73

=== PAGE 5/73 ===
AIM · INPUT VISIBILITY RECONSTRUCTION
AIM: Attention Mask and Targets
Output row sees → x₁ x₂ x₃ x₄ x₅ Next target
Input x1 ● ● — — — x₂ · excluded
Input x2 ● ● — — — x3 · scored
Input x3 ● ● ● — — x4 · scored
Input x4 ● ● ● ● — x5 · scored
Input x5 ● ● ● ● ● end
Prefix S = 2: x₁ and x₂ see each other. Later rows see only their prefix and past/current inputs.
The x₂ output predicts x₃ without seeing x₃. Prefix targets are excluded.
El-Nouby et al. · AIM (2024) 05 / 73

=== PAGE 6/73 ===
RECONSTRUCTION OBJECTIVES RECONSTRUCTION
MAE vs. AIM
MAE AIM
Visible context Randomly retained patches Prefix and earlier patches
Prediction target Masked patches Next patch in a chosen scan
Output being scored Original pixel values Original pixel values
Transfer Reuse the encoder Reuse the encoder
Both can learn useful context. Neither objective directly names “contact,” “pose,” or “velocity.”
The target is similar; the available evidence is different.
 · He et al. · MAE (2022) El-Nouby et al. · AIM (2024) 06 / 73

=== PAGE 7/73 ===
RECONSTRUCTION · OBJECTIVE AND DOWNSTREAM TASK RECONSTRUCTION
Pixel MSE and Task Relevance
Large background
Small contact region can determine the task.
At equal per-pixel error: 9,000 background pixels contribute
90× more than 100 contact pixels.
With limited capacity, reducing a large predictable texture error can pay
more than preserving a small task cue.
L  =MSE   (  −P 1 p=1 ∑
P
x^p x  )p 2
This is a mismatch of weights and task value, not a rule that MSE always ignores objects.
 · He et al. · MAE (2022) CIS 6280 · Fall 2026 07 / 73

=== PAGE 8/73 ===
RECONSTRUCTION AND UNCERTAINTY RECONSTRUCTION
Point Predictions and Conditional Means
50% left 50% right
Mean: neither answer
This is the optimal deterministic answer under squared error.
A distribution can assign probability to both possibilities.
(c) =x^∗ E[x ∣c]
Generative target: p
 
(x
 
∣ϕ T x
 
)C
Averaging answers and representing uncertainty are different learning problems.
 · Wei et al. · DiffMAE (2023) CIS 6280 · Fall 2026 08 / 73

=== PAGE 9/73 ===
GENERATIVE RECONSTRUCTION · ORIGINAL RESULTS RECONSTRUCTION
DiffMAE
DiffMAE Figure 1 · successive denoising outputs
Visible patches condition a sequence of denoising steps.
A sampled completion can choose a coherent outcome.
The encoder is also evaluated through downstream
recognition.
(We will talk about diffusion in later lectures.)
Generative reconstruction can learn useful features; realism alone does not certify them.
Wei et al. · DiffMAE (2023) 09 / 73

=== PAGE 10/73 ===
CONTRASTIVE LEARNING · PAIRED VIEWS CONTRASTIVE LEARNING
Positive Pairs
View 1 View 2
The answer can be a relationship between observations, rather than the missing pixels.
Contrastive learning asks: which views belong together?
 · Chen et al. · SimCLR (2020) Caron et al. · DINO (2021) 10 / 73

=== PAGE 11/73 ===
CONTRASTIVE LEARNING · INTUITION CONTRASTIVE LEARNING
Contrastive Learnin
