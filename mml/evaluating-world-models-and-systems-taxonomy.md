---
id: domain_synthesis:evaluating-world-models-and-systems-taxonomy
title: "Why Visual Video Benchmarks Mislead World-Model Selection"
source: "research/deep-surveys/evaluating-world-models-and-systems-taxonomy.md"
source_sha256: "db8042f88f7288cff16e0ff2215d6f3b0a3a527912ce0098b7a5ab3e4a4e691a"
inspection_scope: "complete_source_read"
fundamental_limit: "incentive_or_proxy_gap"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Visual Video Benchmarks Mislead World-Model Selection

A world simulator can rank first on visual aesthetics while breaking basic physical laws. Standard video scores grade surface texture polish. They do not test object permanence or causal action effects.

This brief synthesizes 28 inspected CIS 6280 external resources. Seven video or gated links remain tracked as `metadata_only`. It explains why evaluation must separate visual rendering from closed-loop utility.

## Why do photorealistic video scores hide broken physics?

Metrics such as FID and FVD check local texture statistics against real clips. A generator can earn top visual marks while violating mass conservation or shrinking occluded objects.

This creates an `incentive_or_proxy_gap` limit. Optimizing aesthetic scores rewards glossy hallucinations rather than physical truth or decision utility.

Open-loop replay hides failures further. Scoring a model on fixed recorded clips never tests what happens after an agent's own action changes the future.

## Why does the functional taxonomy split Renderers, Simulators, and Planners?

World Labs' Functional Taxonomy assigns every world model to one of three roles:

- **Renderers (Genie):** output pixels from abundant 2D video. They trade persistent 3D state for visual plausibility.
- **Simulators (Marble, GAIA-4, AIDO Cell):** track persistent 3D, sensor, or cellular state. They face severe training-data scarcity.
- **Planners (DreamerV3, V-JEPA 2, DINO-WM):** optimize compact latent dynamics for fast control. They hide fine visual detail.

Confusing a Renderer with a Simulator causes deployment failures. Teams ship polished video generators where persistent geometry and causal reactivity are required.

## Why must evaluation test counterfactual reactivity and closed-loop utility?

Reliable world-model evaluation replaces passive replay with active interventions. Counterfactual tests verify whether the environment reacts honestly when an agent leaves logged paths.

In driving, world-on-rails replay keeps surrounding cars on fixed trajectories even when the ego car changes lanes. Safety validation requires physical conservation checks and closed-loop task success under shift.

## Why does the verification lab quantify a 61-point proxy loss?

In `lab08_visual_proxy_vs_physics_eval` (`data/exports/lab-verification-results.json`), teams choose a model by visual score versus control utility:

- **Top visual-proxy model (2D renderer):** reaches only `31.0%` closed-loop control success.
- **Top physical-utility model (3D action model):** reaches `92.0%` closed-loop control success.
- **Proxy selection loss:** `61.0` percentage points lost by ranking on visual polish alone.

Visual leaderboards steer teams toward the wrong architecture whenever physics governs success.

## Why does no single universal benchmark solve world-model evaluation yet?

Short creative video previews with zero physical stakes may need only visual aesthetics. The proxy gap bites whenever real decisions depend on physical truth.

Across domains, world models span incompatible interfaces—pixels, meshes, driving sensors, living cells, and robot torques. Unified cross-domain closed-loop benchmarks remain an open problem.

Comparing systems fairly therefore requires naming the functional role first. Teams must match each evaluation metric directly to downstream control stakes.

## Why does this transfer to driving validation and how can it be disproved?

Consider a driving team comparing Simulator A (top visual score, world-on-rails traffic) against Simulator B (reactive nearby drivers). Simulator B gives trustworthy lane-change validation.

Simulator A's non-reactive traffic hides collision risk behind a glossy proxy score. Visual quality never tests how surrounding drivers brake or swerve.

This claim would be disproved if visual leaderboard winners consistently ranked highest on counterfactual tests, 3D permanence, and real-robot closed-loop success.
