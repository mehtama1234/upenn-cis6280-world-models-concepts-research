"""House artwork for this site's pages: drawings, line icons and hand-drawn bar charts.

The drawings in art/drawings/ come from the house course boards (isometric line drawings on warm paper,
ink edges, one rust part in focus). art/art.css styles them from the kit's colour tokens, so they follow the
reader's light or dark setting. Text inside a drawing is 14 px or more; chart words are HTML for the same reason.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "art"
LABELS = ("Measured", "Simulated", "Planning estimate", "Assumed", "Not known", "Illustrative")


def esc(s: object) -> str:
    return html.escape(str(s or ""), quote=True)


def css() -> str:
    return (ART / "art.css").read_text(encoding="utf-8")


def drawing(name: str) -> str:
    """The SVG of one drawing; a name without a variant joins the wide and the phone versions."""
    d = ART / "drawings"
    if (d / f"{name}.svg").exists():
        return (d / f"{name}.svg").read_text(encoding="utf-8").strip()
    parts = sorted(d.glob(f"{name}-*.svg"))
    if not parts:
        raise FileNotFoundError(name)
    return "".join(p.read_text(encoding="utf-8").strip() for p in parts)


def figure(name: str, scope: str, title: str, label: str, caption: str, source: str = "", extra: str = "") -> str:
    if label not in LABELS:
        raise ValueError(f"{label!r} is not a house evidence label")
    chip = label.lower().replace(" ", "-")
    src = f'<p class="art-fig__src">Source: {source}</p>' if source else ""
    return (f'<figure class="art-fig {extra}"><figcaption class="art-fig__head"><span>{esc(title)}</span>'
            f'<span class="art-chip art-chip--{chip}">{esc(label)}</span></figcaption>'
            f'<div class="art-fig__pad art {esc(scope)}">{drawing(name)}</div>'
            f'<p class="art-fig__cap">{esc(caption)}</p>{src}</figure>')


_ICONS: dict[str, str] | None = None


def icon(name: str, big: bool = False, label: str = "") -> str:
    global _ICONS
    if _ICONS is None:
        _ICONS = json.loads((ART / "icons.json").read_text(encoding="utf-8"))
    a11y = f'role="img" aria-label="{esc(label)}"' if label else 'aria-hidden="true"'
    cls = "art-ic art-ic--lg" if big else "art-ic"
    return f'<svg class="{cls}" viewBox="0 0 24 24" {a11y} focusable="false">{_ICONS[name]}</svg>'


def bars(title: str, rows: list[dict], label: str, source: str, axis: str = "", soft_all: bool = False) -> str:
    """A bar chart drawn to scale from zero. rows: {label, value, display, strong}."""
    if label not in LABELS:
        raise ValueError(label)
    top = max((abs(float(r["value"])) for r in rows), default=1.0) or 1.0
    lis = []
    for r in rows:
        w = abs(float(r["value"])) / top * 100
        soft = "" if (r.get("strong") and not soft_all) else " art-bars__bar--soft"
        lis.append(f'<li><span class="art-bars__lab">{esc(r["label"])}</span><span class="art-bars__lane">'
                   f'<span class="art-bars__bar{soft}" style="width:{w:.2f}%"></span></span>'
                   f'<span class="art-bars__val">{esc(r["display"])}</span></li>')
    ax = f'<p class="art-bars__axis">{esc(axis)}</p>' if axis else ""
    chip = label.lower().replace(" ", "-")
    return (f'<figure class="art-fig"><figcaption class="art-fig__head"><span>{esc(title)}</span>'
            f'<span class="art-chip art-chip--{chip}">{esc(label)}</span></figcaption>'
            f'<ul class="art-bars" role="list">{"".join(lis)}</ul>{ax}<p class="art-fig__src">Source: {source}</p></figure>')
