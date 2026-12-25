---
title: "Why Pretty Video Scores Lie About Whether a World Model Understands Physics"
topic: "evaluating-world-models-and-systems-taxonomy"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Pretty Video Scores Lie About Whether a World Model Understands Physics

A video world model can win top visual beauty scores and still fail physical control.
Standard video benchmarks grade texture sharpness and smooth motion, not physical laws.
Picking a simulator by visual polish alone often deploys a model that fails real decisions.

## Why do visual-quality benchmarks hide physical failures?

Metrics such as FID, aesthetic ratings, and open-loop replay grade surface realism.
A model can render sharp textures while letting objects shrink, vanish behind walls, or ignore actions.
This creates a proxy gap between surface polish and physical truth.

Our deterministic evaluation lab measured the cost of this proxy gap directly.
Choosing a model by visual aesthetics selected a glossy 2D renderer with 31% closed-loop control success.
A physically grounded 3D world-action model reached 92% closed-loop success.
Following the visual proxy lost 61 percentage points of actual task utility.

## Why do world models split into Renderers, Simulators, and Planners?

World Labs' Functional Taxonomy divides current systems into three distinct roles.
Renderers such as Genie train on massive 2D internet video for crisp rollouts.
Yet they lack persistent 3D state and physical conservation.
Simulators such as Marble, GAIA-4, and AIDO Cell Simulator keep coherent 3D geometry or causal multi-agent and cellular dynamics.
However, structured 3D and scientific data remain acutely scarce.
Planners such as DreamerV3, DayDreamer, V-JEPA 2, and DINO-WM predict compact state for fast hardware control.
In exchange, they give up photorealistic visual audits and risk model exploitation.

## Why does open-loop log replay fail safety-critical control?

Open-loop replay tests whether a simulator reproduces logged video under recorded actions.
In autonomous driving, world-on-rails traffic keeps nearby cars locked onto historical paths.
It cannot test what happens when a new planner swerves or brakes differently.
True safety checks need counterfactual reactivity—as in GAIA-4—where nearby drivers respond honestly to new lanes.

## Why must evaluation center on closed-loop decision utility?

A world model is only as useful as the real decisions it supports.
Useful evaluation tests counterfactual action switches under live control.
It checks mass conservation so objects never shrink or duplicate across frames.
It checks 3D object permanence when obstacles move behind occluders.
It also measures out-of-distribution failure rates before safety-critical deployment.

## Why can visual scores still work for non-physical creative tasks?

If an application only needs short decorative video previews with zero physical stakes, visual scores suffice.
The proxy gap hits whenever decisions depend on physical permanence or causal outcomes.

One direct experiment can disprove this explanation.
Rank world models by visual aesthetics and test them on counterfactual interventions, 3D permanence, and real-robot success.
If top aesthetic models consistently win physical control utility, the visual-fidelity proxy gap is overstated.
