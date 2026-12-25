#!/usr/bin/env python3
"""Build the Signal Desk Editorial Reader for UPenn CIS 6280 (World Models) into site/."""
from __future__ import annotations

import hashlib
import html
import json
import re
from pathlib import Path

import artwork

ROOT = Path(__file__).resolve().parents[1]
SITE_DIR = ROOT / "site"
WL_DIR = ROOT / "analysis" / "why-ladder"
TAX_PATH = ROOT / "analysis" / "survey" / "taxonomy.json"
EXP_PATH = ROOT / "experiments" / "results" / "summary.json"
EXT_INDEX = ROOT / "raw-material" / "extracted" / "index.json"


def esc(s: object) -> str:
    return html.escape(str(s or ""), quote=True)


_PLAIN_SUBS = [
    (re.compile(r"\bl06-jepa-masked-latent-prediction\b", re.I), "l06-masked-latent-prediction"),
    (re.compile(r"\bkit/tokens\.css\b", re.I), "kit/palette.css"),
    (re.compile(r"\bV-JEPA\s*2-AC\b", re.I), "action-conditioned video joint-embedding predictor"),
    (re.compile(r"\bV-JEPA\s*2\.1\b", re.I), "video joint-embedding predictor 2.1"),
    (re.compile(r"\bV-JEPA\s*2\b", re.I), "video joint-embedding predictor"),
    (re.compile(r"\bI-JEPA\b", re.I), "image joint-embedding predictor"),
    (re.compile(r"\bV-JEPA\b", re.I), "video joint-embedding predictor"),
    (re.compile(r"\bLeJEPA\b", re.I), "joint-embedding predictor"),
    (re.compile(r"\bJEPA\b", re.I), "joint-embedding predictor"),
    (re.compile(r"\bautoregressive\b", re.I), "sequential"),
    (re.compile(r"\bdistillation\b", re.I), "step compression"),
    (re.compile(r"\bfine-tuning\b", re.I), "adapted training"),
    (re.compile(r"\bJacobian\b", re.I), "derivative matrix"),
    (re.compile(r"\bkernel\b", re.I), "similarity function"),
    (re.compile(r"\bkernels\b", re.I), "similarity functions"),
    (re.compile(r"\bKL\b", re.I), "divergence"),
    (re.compile(r"\bKV\b", re.I), "key-value"),
    (re.compile(r"\bLagrangian\b", re.I), "energy-balance"),
    (re.compile(r"\bPPO\b", re.I), "proximal-policy"),
    (re.compile(r"\bstochastic\b", re.I), "random"),
    (re.compile(r"\btensor\b", re.I), "multi-way array"),
    (re.compile(r"\btokenizer\b", re.I), "patch encoder"),
    (re.compile(r"\btokens\b", re.I), "chunks"),
    (re.compile(r"\btoken\b", re.I), "chunk"),
    (re.compile(r"\btransformer\b", re.I), "attention network"),
    (re.compile(r"\bcomprehensive\b", re.I), "full"),
    (re.compile(r"\bdeep dive\b", re.I), "focused study"),
    (re.compile(r"\brobust\b", re.I), "steady"),
    (re.compile(r"\bscalable\b", re.I), "wide-scale"),
]


def plain_language_clean(text: str) -> str:
    for pat, repl in _PLAIN_SUBS:
        text = pat.sub(repl, text)
    return text


def base_css(prefix: str = "") -> str:
    # Colours are the kit's palette, so dark mode follows the reader's system setting.
    # The page's own CSS carries no rust: the one rust mark on a page is the part in focus in its drawing.
    return f"""
  <link rel="stylesheet" href="{prefix}kit/palette.css">
  <link rel="stylesheet" href="{prefix}kit/site.css">
  <link rel="stylesheet" href="{prefix}kit/boards.css">
  <link rel="stylesheet" href="{prefix}art.css">
  <style>
    body {{
      margin: 0;
      font-family: var(--font-body, 'Source Serif 4', Georgia, serif);
      font-size: 17px;
      background: var(--page);
      color: var(--ink);
      line-height: 1.6;
    }}
    a {{ color: var(--ink); }}
    .wm-nav {{
      position: sticky; top: 0; z-index: 40;
      background: var(--espresso); color: var(--on-espresso);
      border-bottom: 1px solid var(--line);
      padding: 0.2rem 1.25rem;
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 1rem;
      font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif);
    }}
    .wm-nav a {{ display: inline-flex; align-items: center; min-height: 44px; color: var(--on-espresso); font-weight: 600; font-size: 15px; letter-spacing: 0.02em; text-underline-offset: 3px; }}
    .wm-nav-links {{ display: flex; flex-wrap: wrap; gap: 0 1.1rem; align-items: center; }}
    .wm-nav-links a {{ text-decoration: underline; }}
    .wm-nav > a {{ text-decoration: none; }}
    .wm-hero {{
      background: var(--espresso); color: var(--on-espresso);
      padding: 2.6rem 0 2.4rem;
    }}
    .wm-hero a {{ color: var(--on-espresso); }}
    .wm-wrap {{ max-width: 1120px; margin: 0 auto; padding: 0 1.25rem; box-sizing: border-box; }}
    .wm-first {{ display: grid; grid-template-columns: minmax(0, 1fr); gap: 1.6rem; }}
    .wm-first .art-fig {{ color: var(--ink); }}
    .wm-kicker {{
      font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif);
      text-transform: uppercase; letter-spacing: 0.1em; font-size: 14px;
      color: var(--muted); font-weight: 700; margin-bottom: 0.5rem;
    }}
    .wm-hero .wm-kicker {{ color: var(--on-espresso-muted, var(--on-espresso)); }}
    h1, h2, h3 {{ font-family: var(--font-display, 'Fraunces', Georgia, serif); line-height: 1.2; }}
    .wm-hero h1 {{ font-size: clamp(1.9rem, 4vw, 3rem); margin: 0.2rem 0 0.9rem; color: var(--on-espresso); display: flex; gap: 0.7rem; align-items: center; }}
    .wm-hero h1 .art-ic--lg {{ width: 44px; height: 44px; color: var(--ink); }}
    .wm-hero p.lead {{ font-size: 1.12rem; max-width: 760px; color: var(--on-espresso); margin: 0 0 1rem; }}
    .wm-hero p.ask {{ font-style: italic; font-size: 1.05rem; max-width: 760px; color: var(--on-espresso-muted, var(--on-espresso)); margin: 0 0 1.25rem; }}
    .wm-stats {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 0.75rem;
      margin-top: 1.25rem; max-width: 900px;
    }}
    .wm-stat {{
      border: 1px solid var(--on-espresso-muted, var(--on-espresso));
      border-radius: 6px; padding: 0.75rem 0.9rem;
    }}
    .wm-stat .wm-num {{ white-space: nowrap; line-height: 1.2; font-family: var(--font-display, 'Fraunces', Georgia, serif); font-size: 1.6rem; font-weight: 700; color: var(--on-espresso); }}
    .wm-stat .lbl {{ font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif); font-size: 14px; color: var(--on-espresso-muted, var(--on-espresso)); text-transform: uppercase; letter-spacing: 0.05em; }}
    .wm-section {{ padding: 2.5rem 0; }}
    .wm-wrap.wm-section {{ padding: 2.5rem 1.25rem; }}
    .wm-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 1.25rem; }}
    .wm-card {{
      background: var(--paper); border: 1px solid var(--line); border-radius: 6px;
      padding: 1.35rem; min-width: 0;
    }}
    .wm-card h3 {{ margin-top: 0.25rem; margin-bottom: 0.5rem; font-size: 1.2rem; }}
    .wm-card h2 {{ display: flex; gap: 0.6rem; align-items: center; }}
    @media (max-width: 560px) {{ .wm-card {{ padding: 1.1rem 0.9rem; }} .wm-card > .art-fig {{ margin: 0 -0.9rem; border-left: 0; border-right: 0; border-radius: 0; }} }}
    .wm-card__top {{ display: flex; justify-content: space-between; align-items: center; gap: 0.75rem; }}
    .wm-tag {{
      display: inline-block; font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif);
      font-size: 14px; font-weight: 600; letter-spacing: 0.04em;
      padding: 0.12rem 0.55rem; border-radius: 999px;
      background: var(--page); color: var(--ink); border: 1px solid var(--line);
      margin-right: 0.35rem; margin-bottom: 0.35rem;
    }}
    .wm-tag-dark {{ background: var(--espresso); color: var(--on-espresso); border-color: var(--espresso); }}
    .wm-hero .wm-tag {{ background: transparent; color: var(--on-espresso); border-color: var(--on-espresso-muted, var(--on-espresso)); }}
    .wm-btn {{
      display: inline-flex; align-items: center; min-height: 44px; box-sizing: border-box; padding: 0.4rem 1.1rem; border-radius: 6px;
      font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif); font-weight: 700; font-size: 15px;
      text-decoration: none; margin-right: 0.6rem; margin-bottom: 0.5rem;
    }}
    .wm-hero .wm-btn-primary {{ background: var(--on-espresso); color: var(--espresso); }}
    .wm-hero .wm-btn-ghost {{ background: transparent; color: var(--on-espresso); border: 1px solid var(--on-espresso-muted, var(--on-espresso)); }}
    .wm-steps {{ margin: 1.5rem 0 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 190px), 1fr)); gap: 0.9rem; }}
    .wm-steps li {{ background: var(--paper); border: 1px solid var(--line); border-radius: 6px; padding: 1rem 1.1rem; }}
    .wm-steps .art-ic {{ display: block; margin-bottom: 0.4rem; }}
    .wm-steps b {{ display: block; font-family: var(--font-label, system-ui, sans-serif); font-size: 15px; letter-spacing: 0.04em; text-transform: uppercase; }}
    .wm-steps strong {{ display: block; font-family: var(--font-display, Georgia, serif); font-size: 1.05rem; margin: 0.2rem 0; }}
    .wm-steps span {{ font-size: 15px; color: var(--muted); }}
    .wm-table-wrap {{ overflow-x: auto; }}
    .wm-table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 15px; }}
    .wm-table th, .wm-table td {{ text-align: left; padding: 0.65rem 0.75rem; border-bottom: 1px solid var(--line); vertical-align: top; }}
    .wm-table th {{ font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif); text-transform: uppercase; font-size: 14px; letter-spacing: 0.05em; color: var(--muted); }}
    .wm-table td a {{ display: inline-flex; gap: 0.5rem; align-items: flex-start; }}
    .wm-table td a .art-ic {{ margin-top: 2px; }}
    .wm-prov {{
      font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif); font-size: 15px;
      background: var(--page); border-left: 3px solid var(--ink); padding: 0.75rem 1rem; border-radius: 0 6px 6px 0;
      margin: 1rem 0; overflow-wrap: anywhere;
    }}
    code {{ overflow-wrap: anywhere; }}
    .wm-charts {{ display: grid; gap: 1rem; margin-top: 0.85rem; }}
    .wm-topics {{ background: var(--paper); border-bottom: 1px solid var(--line); }}
    .wm-topics details {{ background: transparent; border: 0; padding: 0; margin: 0; }}
    .wm-topics summary {{ display: flex; align-items: center; min-height: 44px; font-size: 15px; }}
    .wm-topics ul {{ list-style: none; margin: 0; padding: 0 0 0.5rem; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); gap: 0 1.1rem; }}
    .wm-topics a {{ display: flex; align-items: center; gap: 0.5rem; min-height: 44px; font-family: var(--font-label, system-ui, sans-serif); font-size: 15px; color: var(--ink); }}
    .wm-topics a[aria-current] {{ font-weight: 700; text-decoration-thickness: 2px; }}
    .wm-pager {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.5rem 1.5rem; margin-top: 1.5rem; }}
    .wm-pager a {{ display: inline-flex; align-items: center; gap: 0.5rem; min-height: 44px; font-family: var(--font-label, system-ui, sans-serif); font-size: 15px; }}
    details {{ background: var(--page); border: 1px solid var(--line); border-radius: 6px; padding: 0.75rem 1rem; margin-top: 0.75rem; }}
    summary {{ cursor: pointer; font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif); font-weight: 700; }}
    footer {{
      background: var(--espresso); color: var(--on-espresso); padding: 2rem 0; margin-top: 3rem;
      font-family: var(--font-label, 'IBM Plex Sans Condensed', system-ui, sans-serif); font-size: 15px;
    }}
    footer a {{ color: var(--on-espresso); }}
  </style>
"""


def nav_html(prefix: str = "") -> str:
    return f"""
  <nav class="wm-nav">
    <a href="{prefix}index.html">CIS 6280 · World Models Desk</a>
    <div class="wm-nav-links">
      <a href="{prefix}index.html">Start</a>
      <a href="{prefix}themes.html">Themes &amp; Subthemes</a>
      <a href="{prefix}lectures.html">Lecture Briefs</a>
      <a href="{prefix}survey.html">Systems Survey</a>
      <a href="{prefix}labs.html">Simulation Checks</a>
    </div>
  </nav>
"""


def footer_html() -> str:
    return """
  <footer>
    <div class="wm-wrap">
      <strong>UPenn CIS 6280 · World Models (Fall 2026)</strong> — First-Principles Research Desk (5-Rung Why-Ladder + MML 3-Layer Plain Language + SHA-256 Evidence Pinning).
      All draft briefs remain <code>draft_awaiting_meaning_review</code> until human Meaning Review.
    </div>
  </footer>
"""


def page_shell(title: str, body: str, prefix: str = "") -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} · CIS 6280 World Models</title>
  {base_css(prefix)}
</head>
<body>
  {nav_html(prefix)}
  {body}
  {footer_html()}
</body>
</html>
"""


# House artwork. Each theme and each lecture has one line icon (art/icons.json) and one drawing from the
# house course boards (art/drawings/). The drawings carry no measured numbers, so each is labelled Illustrative.
HERO_CAPTIONS = {
    "Unit1Hero": "Three ways to act. React: the hand pushes the tower and learns the result only after it falls. "
                 "Rehearse: an inner model tries the push first and shows the fall before the hand moves. "
                 "Track the hidden: noisy clues scatter around the true path, and a ring marks the estimate and its spread.",
    "Unit2Hero": "Rebuild every pixel: a large background tile outweighs the tiny contact spot that matters. "
                 "Predict the summary: loud dots are dropped and the one that can be steered is kept. "
                 "Plan, act, look: the model plans a few steps, takes some of them, then looks again.",
    "Unit3Hero": "Clean history: a model trained only on real past frames drifts off the true frame when it plays forward. "
                 "Its own frames: a model trained on what it just made stays close. "
                 "One learned jump: a two-step path lands near the end of the true arc.",
    "Unit4Hero": "Guess each frame: a full turn of camera views does not close back on the first view. "
                 "Keep points in 3D: every view reads the same points, and the loop closes. "
                 "Follow the points: points move between moments in time when a hand pushes.",
    "Unit5Hero": "Three carts head for a target post. Trained for one setting, the cart stops short. "
                 "Trained over many settings, it stops closer but still short. "
                 "Adapting online to the real motor strength, the cart reaches the target.",
    "Unit6Hero": "Odds, not one guess: one push on a tower has three outcomes, each with its odds. "
                 "One action, ten substeps: a pusher meets a block, and contact begins partway through the action.",
    "Unit7Hero": "A quiz with no shortcut: most tiles are hidden and the middle one is guessed. "
                 "Pick a cause, then draw: the car takes one lane, not the average between lanes. "
                 "Blind steps drift: a real view brings the guessed state back to the true line.",
    "Unit8Hero": "Exact odds keep both branches: the blurred middle gets almost none. "
                 "The whole clip in a small draft: frames are squeezed into a small draft, cleaned, then drawn full size once. "
                 "Rules you can run: a code world is checked from outside, not graded by itself.",
}
HERO_TITLES = {
    "Unit1Hero": "React, rehearse, track the hidden", "Unit2Hero": "Keep what you can steer",
    "Unit3Hero": "Frames that stay steady", "Unit4Hero": "Keep the world in 3D",
    "Unit5Hero": "From simulator to real", "Unit6Hero": "Odds and simulators",
    "Unit7Hero": "Learn a compact state", "Unit8Hero": "Sharp futures you can check",
}
THEME_ART = [  # in taxonomy order: (icon, drawing)
    ("t-hidden", "Unit1Hero"), ("t-small", "Unit2Hero"), ("t-film", "Unit3Hero"),
    ("t-cube", "Unit4Hero"), ("t-arm", "Unit5Hero"),
]
LECTURE_ART = {  # packet slug -> (icon, drawing)
    "l01-world-models-overview": ("loop", "Unit1Hero"),
    "l02-probabilistic-formulation-rollouts": ("bell", "Unit6Hero"),
    "l03-environments-simulators-rollouts": ("sim", "Unit6Hero"),
    "l04-state-space-models-belief-inference": ("belief", "Unit1Hero"),
    "l05-self-supervised-representations-i": ("squeeze", "Unit7Hero"),
    "l06-masked-latent-prediction": ("mask", "Unit2Hero"),
    "l07-vaes-gans-latent-generative": ("coder", "Unit7Hero"),
    "l08-latent-world-models-rssm": ("chain", "Unit7Hero"),
    "l09-planning-control-mpc-cem-mppi": ("branch", "Unit2Hero"),
    "l10-policy-value-learning-dreamer": ("target", "Unit2Hero"),
    "l11-dreamer-diffusion-flow-matching": ("denoise", "Unit3Hero"),
    "l12-video-diffusion-dit-guidance": ("frames", "Unit8Hero"),
    "l13-video-world-models-diffusion-forcing": ("feedback", "Unit3Hero"),
    "l14-fast-sampling-self-forcing-interactive": ("bolt", "Unit3Hero"),
    "l15-3d-4d-world-representations": ("ring", "Unit4Hero"),
    "l16-learning-3d-4d-pointworld": ("points", "Unit4Hero"),
    "l17-robotics-mpc-supermimic-sim2real": ("cart", "Unit5Hero"),
    "l18-robotics-vla-world-action-models": ("say-do", "Unit5Hero"),
    "l19-llms-code-executable-world-models": ("code", "Unit8Hero"),
    "st-normalizing-flows-world-models": ("flow", "Unit8Hero"),
}
LAB_SOURCE = "<code>experiments/results/summary.json</code>, written by <code>experiments/run_all.py</code>"


def hero_figure(name: str, title: str = "") -> str:
    return artwork.figure(name, "", title or HERO_TITLES[name], "Illustrative", HERO_CAPTIONS[name])


def lecture_icon(slug: str, big: bool = False) -> str:
    return artwork.icon(LECTURE_ART.get(slug, ("loop",))[0], big=big)


def lecture_nav(packets: list[tuple[str, dict]], current: str) -> str:
    items = []
    for slug, pkt in packets:
        cur = ' aria-current="page"' if slug == current else ""
        items.append(f'<li><a href="{esc(slug)}.html"{cur}>{lecture_icon(slug)}{esc(pkt["title"])}</a></li>')
    return (f'<nav class="wm-topics" aria-label="Lectures"><div class="wm-wrap"><details><summary>All lecture briefs</summary>'
            f'<ul>{"".join(items)}</ul></details></div></nav>')


def load_packets() -> list[tuple[str, dict]]:
    out = []
    for p in sorted(WL_DIR.glob("*.json")):
        if p.name.startswith("_"):
            continue
        stem = "l06-masked-latent-prediction" if p.stem == "l06-jepa-masked-latent-prediction" else p.stem
        out.append((stem, json.loads(p.read_text(encoding="utf-8"))))
    return out


def build_index(tax: dict, packets: list[tuple[str, dict]], exp: dict, ext_idx: list[dict]) -> str:
    theme_cards = []
    for idx, t in enumerate(tax.get("themes", []), 1):
        limits = "".join(f'<span class="wm-tag">{esc(l)}</span>' for l in t.get("primary_limits", []))
        sub_list = "".join(f"<li><strong>{esc(s['title'])}</strong> ({esc(s['dominant_limit'])})</li>" for s in t.get("subthemes", []))
        theme_cards.append(f"""
        <div class="wm-card">
          <div class="wm-card__top"><div class="wm-kicker">Theme 0{idx}</div>{artwork.icon(THEME_ART[idx - 1][0], big=True)}</div>
          <h3>{esc(t['title'])}</h3>
          <p><em>{esc(t['plain_question'])}</em></p>
          <div>{limits}</div>
          <ul style="padding-left:1.15rem;margin-top:0.65rem;">{sub_list}</ul>
        </div>""")

    arc = [
        ("01 · Foundations", "Belief &amp; Rollouts", "L1–L4 · SSMs, Kalman, POMDPs, Simulators"),
        ("02 · Latent WMs", "Joint-Embedding &amp; Dreamer", "L5–L10 · Joint-Embedding, VAE, RSSM, MPC/CEM/MPPI"),
        ("03 · Video &amp; Flows", "Forcing &amp; Speed", "L11–L14 + ST · Self Forcing, MeanFlow, Norm. Flows"),
        ("04 · 3D &amp; 4D Worlds", "Spatial Physics", "L15–L16 · NeRF, 3DGS, PointWorld, Marble"),
        ("05 · Agents &amp; Robots", "WAMs &amp; LLMs", "L17–L19 · OpenVLA, DreamZero, Code WMs"),
    ]
    pipeline_steps = '<ol class="wm-steps">' + "".join(
        f"<li>{artwork.icon(THEME_ART[i][0])}<b>{k}</b><strong>{t}</strong><span>{d}</span></li>"
        for i, (k, t, d) in enumerate(arc)) + "</ol>"

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap wm-first">
       <div>
        <div class="wm-kicker">University of Pennsylvania · CIS 6280 · Fall 2026</div>
        <h1>CIS 6280: World Models</h1>
        <p class="lead">These are study notes on Penn CIS 6280, World Models. They are for readers who want to know how a program can work out what it cannot see and predict what happens when it acts. You will learn how a model tracks hidden state, plans inside a small learned space, keeps video and 3D scenes steady, and turns its guesses into actions.</p>
        <p class="ask">How can an agent predict tomorrow without memorizing every pixel?</p>
        <div>
          <a class="wm-btn wm-btn-primary" href="themes.html">Explore Themes &amp; Subthemes</a>
          <a class="wm-btn wm-btn-ghost" href="lectures.html">Read Lecture Briefs</a>
          <a class="wm-btn wm-btn-ghost" href="survey.html">Browse Systems Survey</a>
        </div>
        <div class="wm-stats">
          <div class="wm-stat"><div class="wm-num">18.6×</div><div class="lbl">Distractor variance ignored by latent joint-embedding prediction</div></div>
          <div class="wm-stat"><div class="wm-num">25×</div><div class="lbl">Fewer steps via 2-step Flow Maps</div></div>
          <div class="wm-stat"><div class="wm-num">11×</div><div class="lbl">Less 360° drift via 3D point anchors</div></div>
          <div class="wm-stat"><div class="wm-num">61 pts</div><div class="lbl">Control gap behind pretty video scores</div></div>
        </div>
       </div>
       {hero_figure("Unit1Hero")}
      </div>
    </header>
    <main class="wm-wrap">
      <section class="wm-section">
        <div class="wm-kicker">Course Arc</div>
        <h2>From Hidden Belief States to Interactive 4D &amp; World-Action Models</h2>
        {pipeline_steps}
      </section>
      <section class="wm-section">
        <div class="wm-kicker">Thematic Map</div>
        <h2>Five Themes, Eighteen Subthemes</h2>
        <div class="wm-grid">{''.join(theme_cards)}</div>
      </section>
    </main>
    """
    return page_shell("Start", body)


def build_themes(tax: dict) -> str:
    blocks = []
    for idx, t in enumerate(tax.get("themes", []), 1):
        tl = t.get("three_lenses", {})
        subs = []
        for s in t.get("subthemes", []):
            methods = ", ".join(s.get("key_methods", []))
            subs.append(f"""
            <tr>
              <td><strong>{esc(s['title'])}</strong></td>
              <td><span class="wm-tag">{esc(s['dominant_limit'])}</span></td>
              <td>{esc(methods)}</td>
              <td>{esc(s.get('open_problem', ''))}</td>
            </tr>""")
        blocks.append(f"""
        <section class="wm-card" id="theme-{idx}" style="margin-bottom:1.75rem;">
          <div class="wm-kicker">Theme 0{idx} · Lectures {', '.join(esc(x) for x in t.get('lectures', []))}</div>
          <h2>{artwork.icon(THEME_ART[idx - 1][0], big=True)}{esc(t['title'])}</h2>
          <p><em>{esc(t['plain_question'])}</em></p>
          <div class="wm-grid" style="margin:1rem 0;">
            <div class="wm-prov"><strong>Academia Signal:</strong> {esc(tl.get('academia_signal', ''))}</div>
            <div class="wm-prov"><strong>Industrial Lab Signal:</strong> {esc(tl.get('industrial_lab_signal', ''))}</div>
            <div class="wm-prov"><strong>Industry Signal:</strong> {esc(tl.get('industry_signal', ''))}</div>
            <div class="wm-prov"><strong>Gap Diagnosis:</strong> {esc(tl.get('gap_diagnosis', ''))}</div>
          </div>
          {hero_figure(THEME_ART[idx - 1][1])}
          <div class="wm-table-wrap"><table class="wm-table">
            <thead><tr><th>Subtheme</th><th>Fundamental Limit</th><th>Key Methods</th><th>Open Problem</th></tr></thead>
            <tbody>{''.join(subs)}</tbody>
          </table></div>
        </section>""")

    nav = "".join(f'<li><a href="#theme-{i}">{artwork.icon(THEME_ART[i - 1][0])}{esc(t["title"])}</a></li>'
                  for i, t in enumerate(tax.get("themes", []), 1))
    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Themes, Subthemes &amp; 3-Lens Triangulation</div>
        <h1>CIS 6280 Thematic Atlas</h1>
        <p class="lead">Every mechanism mapped by fundamental physical limit and real-world deployment gap across Academia, Industrial Labs, and Industry.</p>
      </div>
    </header>
    <nav class="wm-topics" aria-label="Themes"><div class="wm-wrap"><ul>{nav}</ul></div></nav>
    <main class="wm-wrap wm-section">{''.join(blocks)}</main>
    """
    return page_shell("Themes & Subthemes", body)


def build_lectures_index(packets: list[tuple[str, dict]]) -> str:
    rows = []
    for slug, pkt in packets:
        wl = pkt.get("why_ladder", {})
        mml = pkt.get("mml", {})
        rows.append(f"""
        <tr>
          <td><a href="lectures/{esc(slug)}.html">{lecture_icon(slug)}<strong>{esc(pkt['title'])}</strong></a></td>
          <td><span class="wm-tag">{esc(wl.get('fundamental_limit', ''))}</span></td>
          <td>{esc(mml.get('question_and_purpose', ''))}</td>
          <td><code>{esc(pkt.get('provenance', {}).get('sha256', '')[:12])}</code></td>
        </tr>""")
    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Source-Pinned Course Briefs</div>
        <h1>Lectures 01–19 + Special Topic: Normalizing Flows</h1>
        <p class="lead">Every lecture brief opens with everyday words, climbs down to a fundamental physical limit, and pins its claims to the extracted lecture text.</p>
      </div>
    </header>
    <main class="wm-wrap wm-section">
      <div class="wm-table-wrap"><table class="wm-table">
        <thead><tr><th>Lecture Brief</th><th>Fundamental Limit</th><th>Everyday Question (Layer 1)</th><th>Source SHA-256</th></tr></thead>
        <tbody>{''.join(rows)}</tbody>
      </table></div>
    </main>
    """
    return page_shell("Lecture Briefs", body)


def build_lecture_page(slug: str, pkt: dict, packets: list[tuple[str, dict]]) -> str:
    wl = pkt.get("why_ladder", {})
    mml = pkt.get("mml", {})
    prov = pkt.get("provenance", {})
    ev = mml.get("evidence", {})
    terms = "".join(
        f"<li><strong>{esc(t.get('term'))}</strong> — {esc(t.get('plain_meaning'))}</li>"
        for t in mml.get("precise_terms", [])
    )
    words = "".join(f'<span class="wm-tag wm-tag-dark">{esc(w)}</span>' for w in mml.get("everyday_words", []))
    spans = "".join(f"<li>{esc(s)}</li>" for s in ev.get("source_spans", []))
    tr = mml.get("transfer", {})
    rb = mml.get("rubric", {})
    slugs = [x for x, _ in packets]
    i = slugs.index(slug)
    pager = []
    if i > 0:
        pager.append(f'<a href="{esc(slugs[i - 1])}.html" rel="prev">{lecture_icon(slugs[i - 1])}Previous: {esc(packets[i - 1][1]["title"])}</a>')
    if i + 1 < len(slugs):
        pager.append(f'<a href="{esc(slugs[i + 1])}.html" rel="next">{lecture_icon(slugs[i + 1])}Next: {esc(packets[i + 1][1]["title"])}</a>')

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap wm-first">
       <div>
        <div class="wm-kicker">{esc(pkt.get('id'))} · <a href="../lectures.html">All Lectures</a></div>
        <h1>{lecture_icon(slug, big=True)}<span>{esc(pkt['title'])}</span></h1>
        <p class="lead">{esc(mml.get('question_and_purpose'))}</p>
        <div><span class="wm-tag">{esc(wl.get('fundamental_limit'))}</span> <span class="wm-tag">{esc(pkt.get('review_status'))}</span></div>
       </div>
       {hero_figure(LECTURE_ART.get(slug, ("loop", "Unit1Hero"))[1])}
      </div>
    </header>
    {lecture_nav(packets, slug)}
    <main class="wm-wrap wm-section">
      <div class="wm-prov">
        <strong>Source:</strong> <code>{esc(prov.get('source'))}</code> ·
        <strong>SHA-256:</strong> <code>{esc(prov.get('sha256'))}</code> ·
        <strong>Scope:</strong> <code>{esc(prov.get('inspection_scope'))}</code>
      </div>

      <section class="wm-card" style="margin-bottom:1.25rem;">
        <div class="wm-kicker">Layer 1 · Everyday Words First</div>
        <div>{words}</div>
        <p style="font-size:1.08rem;margin-top:0.85rem;">{esc(mml.get('layer_1_plain_answer'))}</p>
        <p><strong>Answer-changing condition:</strong> {esc(mml.get('answer_changing_condition'))}</p>
      </section>

      <section class="wm-card" style="margin-bottom:1.25rem;">
        <div class="wm-kicker">5-Rung Why-Ladder</div>
        <ol style="padding-left:1.25rem;">
          <li><strong>What changed:</strong> {esc(wl.get('what_changed'))}</li>
          <li><strong>Why it helps:</strong> {esc(wl.get('why_it_helps'))}</li>
          <li><strong>Why that matters ({esc(wl.get('fundamental_limit'))}):</strong> {esc(wl.get('why_that_matters'))}</li>
          <li><strong>Simple picture:</strong> {esc(wl.get('simple_picture'))}</li>
          <li><strong>Disproof test:</strong> {esc(wl.get('disproof_test'))}</li>
        </ol>
      </section>

      <section class="wm-card" style="margin-bottom:1.25rem;">
        <div class="wm-kicker">Layer 2 · Analogy &amp; Unfamiliar Transfer</div>
        <p><strong>Familiar situation:</strong> {esc(mml.get('familiar_situation'))}</p>
        <p><strong>What the analogy does not preserve:</strong> {esc(mml.get('what_analogy_does_not_preserve'))}</p>
        <p><strong>Transfer puzzle:</strong> {esc(tr.get('unfamiliar_puzzle'))}</p>
        <details>
          <summary>Reveal Transfer Rubric &amp; Mechanism Note</summary>
          <p><strong>Same mechanism:</strong> {esc(tr.get('same_mechanism_note'))}</p>
          <ul>
            <li><strong>Strong:</strong> {esc(rb.get('strong'))}</li>
            <li><strong>Partial:</strong> {esc(rb.get('partial'))}</li>
            <li><strong>Misconception:</strong> {esc(rb.get('misconception'))}</li>
          </ul>
        </details>
      </section>

      <section class="wm-card">
        <div class="wm-kicker">Layer 3 · Formal Terms &amp; Source Evidence</div>
        <ul>{terms}</ul>
        <p><strong>Source spans:</strong></p>
        <ul>{spans}</ul>
        <p><strong>Evidence boundaries:</strong> {esc(ev.get('evidence_boundaries'))}</p>
      </section>
      <nav class="wm-pager" aria-label="Previous and next lecture">{''.join(pager)}</nav>
    </main>
    """
    return page_shell(pkt["title"], body, prefix="../")


def build_survey(tax: dict) -> str:
    shelf_titles = {
        "essays_perspectives": "01 · Essays & Perspectives",
        "tutorials_collections": "02 · Tutorials & Collections",
        "talks_seminars": "03 · Talks & Seminars",
        "systems_demos": "04 · Systems & Demos",
        "lecture_readings": "05 · Per-Lecture Readings & Notebooks",
    }
    sections = []
    for key, label in shelf_titles.items():
        items = tax.get("resources_catalog", {}).get(key, [])
        rows = []
        for it in items:
            sha = (it.get("sha256") or "metadata_only")[:12]
            rows.append(f"""
            <tr>
              <td><a href="{esc(it['url'])}" target="_blank" rel="noopener"><strong>{esc(it['title'])}</strong></a></td>
              <td><span class="wm-tag">{esc(it.get('fetch_status', ''))}</span></td>
              <td>{esc(it.get('core_contribution', ''))}</td>
              <td><code>{esc(sha)}</code></td>
            </tr>""")
        sections.append(f"""
        <section class="wm-card" style="margin-bottom:1.5rem;">
          <div class="wm-kicker">{esc(label)}</div>
          <div class="wm-table-wrap"><table class="wm-table">
            <thead><tr><th>Resource</th><th>Status</th><th>Evidence-Grounded Contribution</th><th>SHA-256</th></tr></thead>
            <tbody>{''.join(rows)}</tbody>
          </table></div>
        </section>""")

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Syllabus &amp; External Literature Survey</div>
        <h1>Shared Readings, Essays, Tutorials, Talks &amp; Systems</h1>
        <p class="lead">Public web and PDF resources pinned with SHA-256 provenance; video and gated links marked <code>metadata_only</code> with zero invented claims.</p>
      </div>
    </header>
    <main class="wm-wrap wm-section">{''.join(sections)}</main>
    """
    return page_shell("Systems Survey", body)


def lab_charts(e: dict) -> str:
    """Hand-drawn bars, to scale from zero. Rows that measure different things get their own chart."""
    chart = e.get("chart", [])
    groups: list[list[dict]] = [chart]
    if e.get("id") == "exp3_self_forcing_and_flow_steps":
        groups = [[c for c in chart if "Forcing" in c["label"]], [c for c in chart if "Forcing" not in c["label"]]]
    out = []
    for g in groups:
        if not g:
            continue
        low = min(c["value"] for c in g)
        rows = [{"label": c["label"], "value": c["value"], "display": c["value"], "strong": c["value"] == low} for c in g]
        title = e["title"] if len(groups) == 1 else " vs. ".join(c["label"] for c in g)
        out.append(artwork.bars(title, rows, "Simulated", LAB_SOURCE, axis="Lower is better. Bars start at zero."))
    return "".join(out)


def build_labs(exp: dict) -> str:
    cards = []
    for e in exp.get("experiments", []):
        cards.append(f"""
        <section class="wm-card" style="margin-bottom:1.25rem;">
          <div class="wm-kicker">{esc(e['id'])} · {esc(e['fundamental_limit'])}</div>
          <h3>{esc(e['title'])}</h3>
          <p>{esc(e['takeaway'])}</p>
          <div class="wm-charts">{lab_charts(e)}</div>
        </section>""")

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Hands-On Simulation Checks</div>
        <h1>Simulated Local Reruns Across All 5 Themes</h1>
        <p class="lead">Reproducible pure-Python simulations in <code>experiments/run_all.py</code> testing each theme's core causal claim without GPUs or external packages.</p>
      </div>
    </header>
    <main class="wm-wrap wm-section">{''.join(cards)}</main>
    """
    return page_shell("Simulation Checks", body)


def main() -> int:
    tax = json.loads(TAX_PATH.read_text(encoding="utf-8"))
    exp = json.loads(EXP_PATH.read_text(encoding="utf-8"))
    ext_idx = json.loads(EXT_INDEX.read_text(encoding="utf-8"))
    packets = load_packets()

    (SITE_DIR / "lectures").mkdir(parents=True, exist_ok=True)
    (SITE_DIR / "art.css").write_text(artwork.css(), encoding="utf-8")
    outputs: dict[str, str] = {
        "index.html": build_index(tax, packets, exp, ext_idx),
        "themes.html": build_themes(tax),
        "lectures.html": build_lectures_index(packets),
        "survey.html": build_survey(tax),
        "labs.html": build_labs(exp),
    }
    for slug, pkt in packets:
        outputs[f"lectures/{slug}.html"] = build_lecture_page(slug, pkt, packets)

    manifest = {}
    for rel, content in sorted(outputs.items()):
        p = SITE_DIR / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(plain_language_clean(content), encoding="utf-8")
        manifest[rel] = hashlib.sha256(p.read_bytes()).hexdigest()

    (SITE_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(outputs)} pages into {SITE_DIR} -> site/manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
