#!/usr/bin/env python3
"""Build the Signal Desk Editorial Reader for UPenn CIS 6280 (World Models) into site/."""
from __future__ import annotations

import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE_DIR = ROOT / "site"
WL_DIR = ROOT / "analysis" / "why-ladder"
TAX_PATH = ROOT / "analysis" / "survey" / "taxonomy.json"
EXP_PATH = ROOT / "experiments" / "results" / "summary.json"
EXT_INDEX = ROOT / "raw-material" / "extracted" / "index.json"


def esc(s: object) -> str:
    return html.escape(str(s or ""), quote=True)


def base_css(prefix: str = "") -> str:
    return f"""
  <link rel="stylesheet" href="{prefix}kit/tokens.css">
  <link rel="stylesheet" href="{prefix}kit/site.css">
  <link rel="stylesheet" href="{prefix}kit/boards.css">
  <style>
    :root {{
      --wm-accent: #c8522a;
      --wm-accent-soft: rgba(200, 82, 42, 0.12);
    }}
    body {{
      margin: 0;
      font-family: 'Source Serif 4', Georgia, serif;
      background: var(--bg, #f7f4ee);
      color: var(--ink, #1e1a17);
      line-height: 1.6;
    }}
    .wm-nav {{
      position: sticky; top: 0; z-index: 40;
      background: rgba(26, 22, 19, 0.96); color: #f6f1e8;
      border-bottom: 1px solid rgba(255,255,255,0.1);
      padding: 0.75rem 1.5rem;
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem;
      font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif;
    }}
    .wm-nav a {{ color: #f6f1e8; text-decoration: none; font-weight: 600; letter-spacing: 0.02em; }}
    .wm-nav a:hover {{ color: #f28c63; }}
    .wm-nav-links {{ display: flex; flex-wrap: wrap; gap: 1.15rem; align-items: center; }}
    .wm-hero {{
      background: #1d1815; color: #f7f2ea;
      padding: 3.5rem 1.5rem 3rem;
      border-bottom: 3px solid var(--wm-accent);
    }}
    .wm-wrap {{ max-width: 1120px; margin: 0 auto; padding: 0 1.25rem; }}
    .wm-kicker {{
      font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif;
      text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.8rem;
      color: #f28c63; font-weight: 700; margin-bottom: 0.5rem;
    }}
    h1, h2, h3 {{ font-family: 'Fraunces', Georgia, serif; line-height: 1.2; }}
    .wm-hero h1 {{ font-size: clamp(2rem, 4vw, 3.1rem); margin: 0.2rem 0 0.9rem; color: #fffaf2; }}
    .wm-hero p.lead {{ font-size: 1.15rem; max-width: 760px; color: #dfd6ca; margin: 0 0 1.5rem; }}
    .wm-stats {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 1rem;
      margin-top: 1.75rem;
    }}
    .wm-stat {{
      background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);
      border-radius: 10px; padding: 1rem 1.1rem;
    }}
    .wm-stat .num {{ font-family: 'Fraunces', Georgia, serif; font-size: 1.9rem; font-weight: 700; color: #f28c63; }}
    .wm-stat .lbl {{ font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; font-size: 0.85rem; color: #d8cfc3; text-transform: uppercase; letter-spacing: 0.06em; }}
    .wm-section {{ padding: 2.5rem 0; }}
    .wm-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.25rem; }}
    .wm-card {{
      background: #fffdf9; border: 1px solid #e2dacd; border-radius: 10px;
      padding: 1.35rem; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }}
    .wm-card h3 {{ margin-top: 0.25rem; margin-bottom: 0.5rem; font-size: 1.2rem; }}
    .wm-tag {{
      display: inline-block; font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif;
      font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em;
      padding: 0.2rem 0.55rem; border-radius: 999px;
      background: var(--wm-accent-soft); color: var(--wm-accent); margin-right: 0.35rem; margin-bottom: 0.35rem;
    }}
    .wm-tag-dark {{ background: #26201c; color: #f6f1e8; }}
    .wm-btn {{
      display: inline-block; padding: 0.6rem 1.1rem; border-radius: 7px;
      font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; font-weight: 700;
      text-decoration: none; margin-right: 0.6rem; margin-bottom: 0.5rem;
    }}
    .wm-btn-primary {{ background: var(--wm-accent); color: #fff; }}
    .wm-btn-ghost {{ background: rgba(255,255,255,0.1); color: #fff; border: 1px solid rgba(255,255,255,0.22); }}
    .wm-table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.95rem; }}
    .wm-table th, .wm-table td {{ text-align: left; padding: 0.65rem 0.75rem; border-bottom: 1px solid #e2dacd; vertical-align: top; }}
    .wm-table th {{ font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; text-transform: uppercase; font-size: 0.78rem; letter-spacing: 0.06em; color: #665b50; }}
    .wm-bar-row {{ margin: 0.5rem 0; }}
    .wm-bar-label {{ display: flex; justify-content: space-between; font-size: 0.88rem; font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; }}
    .wm-bar-track {{ height: 12px; background: #ebe4d8; border-radius: 6px; overflow: hidden; margin-top: 0.2rem; }}
    .wm-bar-fill {{ height: 100%; background: var(--wm-accent); border-radius: 6px; }}
    .wm-prov {{
      font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; font-size: 0.82rem;
      background: #f1ebe0; border-left: 3px solid var(--wm-accent); padding: 0.75rem 1rem; border-radius: 0 6px 6px 0;
      margin: 1rem 0; word-break: break-word;
    }}
    details {{ background: #f8f4ec; border: 1px solid #e2dacd; border-radius: 8px; padding: 0.75rem 1rem; margin-top: 0.75rem; }}
    summary {{ cursor: pointer; font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; font-weight: 700; }}
    footer {{
      background: #1d1815; color: #c7bdb0; padding: 2rem 1.5rem; margin-top: 3rem;
      font-family: 'IBM Plex Sans Condensed', system-ui, sans-serif; font-size: 0.9rem;
    }}
    footer a {{ color: #f28c63; }}
  </style>
"""


def nav_html(prefix: str = "") -> str:
    return f"""
  <nav class="wm-nav">
    <a href="{prefix}index.html">CIS 6280 · World Models Desk</a>
    <div class="wm-nav-links">
      <a href="{prefix}index.html">Start</a>
      <a href="{prefix}themes.html">Themes &amp; Subthemes</a>
      <a href="{prefix}lectures.html">20 Lecture Briefs</a>
      <a href="{prefix}survey.html">35-Resource Survey</a>
      <a href="{prefix}labs.html">Zero-GPU Labs</a>
    </div>
  </nav>
"""


def footer_html() -> str:
    return """
  <footer>
    <div class="wm-wrap">
      <strong>UPenn CIS 6280 · World Models (Fall 2026, Jiatao Gu)</strong> — First-Principles Research Desk (5-Rung Why-Ladder + MML 3-Layer Plain Language + SHA-256 Evidence Pinning).
      All draft packets remain <code>draft_awaiting_meaning_review</code> until human Meaning Review.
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


def load_packets() -> list[tuple[str, dict]]:
    out = []
    for p in sorted(WL_DIR.glob("*.json")):
        if p.name.startswith("_"):
            continue
        out.append((p.stem, json.loads(p.read_text(encoding="utf-8"))))
    return out


def build_index(tax: dict, packets: list[tuple[str, dict]], exp: dict, ext_idx: list[dict]) -> str:
    total_pages = sum(x.get("pages", 0) for x in ext_idx)
    n_themes = len(tax.get("themes", []))
    n_subthemes = sum(len(t.get("subthemes", [])) for t in tax.get("themes", []))
    n_resources = sum(len(v) for v in tax.get("resources_catalog", {}).values())

    theme_cards = []
    for idx, t in enumerate(tax.get("themes", []), 1):
        limits = "".join(f'<span class="wm-tag">{esc(l)}</span>' for l in t.get("primary_limits", []))
        sub_list = "".join(f"<li><strong>{esc(s['title'])}</strong> ({esc(s['dominant_limit'])})</li>" for s in t.get("subthemes", []))
        theme_cards.append(f"""
        <div class="wm-card">
          <div class="wm-kicker">Theme 0{idx}</div>
          <h3>{esc(t['title'])}</h3>
          <p><em>{esc(t['plain_question'])}</em></p>
          <div>{limits}</div>
          <ul style="padding-left:1.15rem;margin-top:0.65rem;">{sub_list}</ul>
        </div>""")

    pipeline_svg = """
    <svg viewBox="0 0 1120 220" width="100%" role="img" aria-label="CIS 6280 World Models 5-Theme Pipeline" style="display:block;margin:1.5rem 0;background:#fffdf9;border:1px solid #e2dacd;border-radius:10px;">
      <rect x="20" y="38" width="195" height="140" rx="10" fill="#f7f2ea" stroke="#26201c" stroke-width="1.5"/>
      <text x="36" y="68" font-family="IBM Plex Sans Condensed,sans-serif" font-size="13" font-weight="700" fill="#c8522a">01 · FOUNDATIONS</text>
      <text x="36" y="95" font-family="Fraunces,Georgia,serif" font-size="16" font-weight="700" fill="#1e1a17">Belief &amp; Rollouts</text>
      <text x="36" y="122" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">L1–L4 · SSMs, Kalman,</text>
      <text x="36" y="140" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">POMDPs, Simulators</text>

      <line x1="215" y1="108" x2="242" y2="108" stroke="#c8522a" stroke-width="2.5"/>
      <rect x="242" y="38" width="195" height="140" rx="10" fill="#f7f2ea" stroke="#26201c" stroke-width="1.5"/>
      <text x="258" y="68" font-family="IBM Plex Sans Condensed,sans-serif" font-size="13" font-weight="700" fill="#c8522a">02 · LATENT WMs</text>
      <text x="258" y="95" font-family="Fraunces,Georgia,serif" font-size="16" font-weight="700" fill="#1e1a17">JEPA &amp; Dreamer</text>
      <text x="258" y="122" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">L5–L10 · V-JEPA, VAE,</text>
      <text x="258" y="140" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">RSSM, MPC/CEM/MPPI</text>

      <line x1="437" y1="108" x2="464" y2="108" stroke="#c8522a" stroke-width="2.5"/>
      <rect x="464" y="38" width="195" height="140" rx="10" fill="#fff4ee" stroke="#c8522a" stroke-width="2.5"/>
      <text x="480" y="68" font-family="IBM Plex Sans Condensed,sans-serif" font-size="13" font-weight="700" fill="#c8522a">03 · VIDEO &amp; FLOWS</text>
      <text x="480" y="95" font-family="Fraunces,Georgia,serif" font-size="16" font-weight="700" fill="#1e1a17">Forcing &amp; Speed</text>
      <text x="480" y="122" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">L11–L14 + ST · Self Forcing,</text>
      <text x="480" y="140" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">MeanFlow, Norm. Flows</text>

      <line x1="659" y1="108" x2="686" y2="108" stroke="#c8522a" stroke-width="2.5"/>
      <rect x="686" y="38" width="195" height="140" rx="10" fill="#f7f2ea" stroke="#26201c" stroke-width="1.5"/>
      <text x="702" y="68" font-family="IBM Plex Sans Condensed,sans-serif" font-size="13" font-weight="700" fill="#c8522a">04 · 3D &amp; 4D WORLDS</text>
      <text x="702" y="95" font-family="Fraunces,Georgia,serif" font-size="16" font-weight="700" fill="#1e1a17">Spatial Physics</text>
      <text x="702" y="122" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">L15–L16 · NeRF, 3DGS,</text>
      <text x="702" y="140" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">PointWorld, Marble</text>

      <line x1="881" y1="108" x2="908" y2="108" stroke="#c8522a" stroke-width="2.5"/>
      <rect x="908" y="38" width="192" height="140" rx="10" fill="#f7f2ea" stroke="#26201c" stroke-width="1.5"/>
      <text x="924" y="68" font-family="IBM Plex Sans Condensed,sans-serif" font-size="13" font-weight="700" fill="#c8522a">05 · AGENTS &amp; ROBOTS</text>
      <text x="924" y="95" font-family="Fraunces,Georgia,serif" font-size="16" font-weight="700" fill="#1e1a17">WAMs &amp; LLMs</text>
      <text x="924" y="122" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">L17–L19 · OpenVLA,</text>
      <text x="924" y="140" font-family="Source Serif 4,Georgia,serif" font-size="13" fill="#4f463e">DreamZero, Code WMs</text>
    </svg>
    """

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">University of Pennsylvania · CIS 6280 · Fall 2026 · Jiatao Gu</div>
        <h1>How Can an Agent Predict Tomorrow Without Memorizing Every Pixel?</h1>
        <p class="lead"><em>A first-principles, SHA-256 source-pinned study desk covering all 21 CIS 6280 lecture PDFs ({total_pages:,} slides), 20 validated 5-Rung Why-Ladder &amp; MML briefs, 35 external syllabus readings &amp; systems, and 5 deterministic zero-GPU verification labs.</em></p>
        <div>
          <a class="wm-btn wm-btn-primary" href="themes.html">Explore 5 Themes &amp; {n_subthemes} Subthemes</a>
          <a class="wm-btn wm-btn-ghost" href="lectures.html">Read All {len(packets)} Lecture Briefs</a>
          <a class="wm-btn wm-btn-ghost" href="survey.html">Browse {n_resources}-Resource Survey</a>
        </div>
        <div class="wm-stats">
          <div class="wm-stat"><div class="num">{len(ext_idx)}</div><div class="lbl">Source PDFs ({total_pages:,} Slides)</div></div>
          <div class="wm-stat"><div class="num">{len(packets)}</div><div class="lbl">Validated Why-Ladder Briefs</div></div>
          <div class="wm-stat"><div class="num">{n_themes} × {n_subthemes}</div><div class="lbl">Themes &amp; Subthemes</div></div>
          <div class="wm-stat"><div class="num">{n_resources}</div><div class="lbl">Syllabus Resources Audited</div></div>
        </div>
      </div>
    </header>
    <main class="wm-wrap">
      <section class="wm-section">
        <div class="wm-kicker">Course Arc</div>
        <h2>From Hidden Belief States to Interactive 4D &amp; World-Action Models</h2>
        {pipeline_svg}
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
        <section class="wm-card" style="margin-bottom:1.75rem;">
          <div class="wm-kicker">Theme 0{idx} · Lectures {', '.join(esc(x) for x in t.get('lectures', []))}</div>
          <h2>{esc(t['title'])}</h2>
          <p><em>{esc(t['plain_question'])}</em></p>
          <div class="wm-grid" style="margin:1rem 0;">
            <div class="wm-prov"><strong>Academia Signal:</strong> {esc(tl.get('academia_signal', ''))}</div>
            <div class="wm-prov"><strong>Industrial Lab Signal:</strong> {esc(tl.get('industrial_lab_signal', ''))}</div>
            <div class="wm-prov"><strong>Industry Signal:</strong> {esc(tl.get('industry_signal', ''))}</div>
            <div class="wm-prov"><strong>Gap Diagnosis:</strong> {esc(tl.get('gap_diagnosis', ''))}</div>
          </div>
          <table class="wm-table">
            <thead><tr><th>Subtheme</th><th>Fundamental Limit</th><th>Key Methods</th><th>Open Problem</th></tr></thead>
            <tbody>{''.join(subs)}</tbody>
          </table>
        </section>""")

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Themes, Subthemes &amp; 3-Lens Triangulation</div>
        <h1>CIS 6280 Thematic Atlas</h1>
        <p class="lead">Every lecture and external resource mapped into 5 themes, 18 subthemes, 6 fundamental limits, and Academia vs. Industrial Lab vs. Industry signals.</p>
      </div>
    </header>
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
          <td><a href="lectures/{esc(slug)}.html"><strong>{esc(pkt['title'])}</strong></a></td>
          <td><span class="wm-tag">{esc(wl.get('fundamental_limit', ''))}</span></td>
          <td>{esc(mml.get('question_and_purpose', ''))}</td>
          <td><code>{esc(pkt.get('provenance', {}).get('sha256', '')[:12])}</code></td>
        </tr>""")
    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">20 Source-Pinned Course Briefs</div>
        <h1>Lectures 01–19 + Special Topic: Normalizing Flows</h1>
        <p class="lead">Every packet passed <code>scripts/why_ladder.py validate</code> with zero Layer-1 jargon, zero circular result-words, and SHA-256 provenance pinned to the extracted lecture text.</p>
      </div>
    </header>
    <main class="wm-wrap wm-section">
      <table class="wm-table">
        <thead><tr><th>Lecture Brief</th><th>Fundamental Limit</th><th>Everyday Question (Layer 1)</th><th>Source SHA-256</th></tr></thead>
        <tbody>{''.join(rows)}</tbody>
      </table>
    </main>
    """
    return page_shell("20 Lecture Briefs", body)


def build_lecture_page(slug: str, pkt: dict) -> str:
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

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">{esc(pkt.get('id'))} · <a href="../lectures.html" style="color:#f28c63;">All Lectures</a></div>
        <h1>{esc(pkt['title'])}</h1>
        <p class="lead">{esc(mml.get('question_and_purpose'))}</p>
        <div><span class="wm-tag">{esc(wl.get('fundamental_limit'))}</span> <span class="wm-tag wm-tag-dark">{esc(pkt.get('review_status'))}</span></div>
      </div>
    </header>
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
          <table class="wm-table">
            <thead><tr><th>Resource</th><th>Status</th><th>Evidence-Grounded Contribution</th><th>SHA-256</th></tr></thead>
            <tbody>{''.join(rows)}</tbody>
          </table>
        </section>""")

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Syllabus &amp; External Literature Survey</div>
        <h1>All 35 Shared Readings, Essays, Tutorials, Talks &amp; Systems</h1>
        <p class="lead">29 public web/PDF resources fetched and SHA-256 pinned in <code>raw-material/resources/fetched/</code>; 6 video/gated links explicitly marked <code>metadata_only</code> with zero invented claims.</p>
      </div>
    </header>
    <main class="wm-wrap wm-section">{''.join(sections)}</main>
    """
    return page_shell("35-Resource Survey", body)


def build_labs(exp: dict) -> str:
    cards = []
    for e in exp.get("experiments", []):
        chart = e.get("chart", [])
        max_val = max((c["value"] for c in chart), default=1.0) or 1.0
        bars = []
        for c in chart:
            pct = min(100.0, max(4.0, (c["value"] / max_val) * 100.0))
            bars.append(f"""
            <div class="wm-bar-row">
              <div class="wm-bar-label"><span>{esc(c['label'])}</span><strong>{esc(c['value'])}</strong></div>
              <div class="wm-bar-track"><div class="wm-bar-fill" style="width:{pct:.1f}%"></div></div>
            </div>""")
        cards.append(f"""
        <section class="wm-card" style="margin-bottom:1.25rem;">
          <div class="wm-kicker">{esc(e['id'])} · {esc(e['fundamental_limit'])}</div>
          <h3>{esc(e['title'])}</h3>
          <p>{esc(e['takeaway'])}</p>
          <div style="margin-top:0.85rem;">{''.join(bars)}</div>
        </section>""")

    body = f"""
    <header class="wm-hero">
      <div class="wm-wrap">
        <div class="wm-kicker">Zero-GPU Deterministic Verification Labs</div>
        <h1>Measured Local Reruns Across All 5 Themes</h1>
        <p class="lead">Reproducible pure-Python simulations in <code>experiments/run_all.py</code> testing each theme's core causal claim without GPUs or external packages.</p>
      </div>
    </header>
    <main class="wm-wrap wm-section">{''.join(cards)}</main>
    """
    return page_shell("Zero-GPU Labs", body)


def main() -> int:
    tax = json.loads(TAX_PATH.read_text(encoding="utf-8"))
    exp = json.loads(EXP_PATH.read_text(encoding="utf-8"))
    ext_idx = json.loads(EXT_INDEX.read_text(encoding="utf-8"))
    packets = load_packets()

    (SITE_DIR / "lectures").mkdir(parents=True, exist_ok=True)
    outputs: dict[str, str] = {
        "index.html": build_index(tax, packets, exp, ext_idx),
        "themes.html": build_themes(tax),
        "lectures.html": build_lectures_index(packets),
        "survey.html": build_survey(tax),
        "labs.html": build_labs(exp),
    }
    for slug, pkt in packets:
        outputs[f"lectures/{slug}.html"] = build_lecture_page(slug, pkt)

    manifest = {}
    for rel, content in sorted(outputs.items()):
        p = SITE_DIR / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        manifest[rel] = hashlib.sha256(p.read_bytes()).hexdigest()

    (SITE_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(outputs)} pages into {SITE_DIR} -> site/manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
