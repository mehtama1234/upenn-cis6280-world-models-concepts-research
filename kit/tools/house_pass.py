#!/usr/bin/env python3
"""House pass: bring a kit stylesheet in line with the house style.

    python3 kit/tools/house_pass.py            # rewrites kit/course.css in place (safe to run again)

port_board_css.py and port_slide_css.py call house() on the CSS they generate, so boards.css and slides.css
get the same pass every time they are rebuilt. What the pass does, rule by rule:

1. Text is 14 px or more: any font size under 14 px (in font-size, the font shorthand, or inside max/clamp)
   is raised to 14 px. Line heights are not touched.
2. One rust mark per page: rust is kept only where a rule marks the one thing in focus (FOCUS below: the
   primary button, a picked column, the step reached, a bar the author marks .rust). Everywhere else rust
   text turns to ink, and rust edges and fills turn to the ink mark (--mark-1), so labels, links, kickers,
   numerals and card edges no longer compete with the focus mark.
Selectors, spacing and layout are not changed.
"""
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

# rules that may keep rust: the one thing in focus on a page
FOCUS = re.compile(r"\.pri\b|\.pick\b|\bli\.at\b|\.bar\.rust\b|\.ck-focus\b")
RUST = re.compile(r"var\(--rust(?:-dark)?\)")
FONT_PX = re.compile(r"(?<![/\d.])(\d+(?:\.\d+)?)px")


def _font(decl):
    prop = decl.split(":", 1)[0].strip().lower()
    if prop not in ("font", "font-size"):
        return decl
    head, val = decl.split(":", 1)
    if prop == "font":
        # only the size token: the first px value that is not a line height
        m = FONT_PX.search(val)
        if m and float(m.group(1)) < 14:
            val = val[:m.start()] + "14px" + val[m.end():]
        # max(12px, ...) inside the size
        val = re.sub(r"max\((\d+(?:\.\d+)?)px", lambda k: "max(14px" if float(k.group(1)) < 14 else k.group(0), val)
        return head + ":" + val
    return head + ":" + FONT_PX.sub(lambda k: "14px" if float(k.group(1)) < 14 else k.group(0), val)


def _rust(decl, focus):
    if focus or not RUST.search(decl):
        return decl
    prop = decl.split(":", 1)[0].strip().lower()
    if prop in ("color", "fill", "stroke", "caret-color", "text-decoration-color", "outline-color"):
        return RUST.sub("var(--ink)", decl)
    return RUST.sub("var(--mark-1)", decl)   # backgrounds, borders, shadows


def house(css):
    out, pos = [], 0
    for m in re.finditer(r"([^{}]*)\{([^{}]*)\}", css):
        sel, body = m.group(1), m.group(2)
        out.append(css[pos:m.start()])
        pos = m.end()
        bare = re.sub(r"/\*.*?\*/", "", sel, flags=re.S)
        if bare.strip().startswith("@") or "--" in body.split(":", 1)[0]:
            out.append(m.group(0)); continue           # at-rule heads and custom-property blocks stay as they are
        focus = bool(FOCUS.search(bare))
        decls = body.split(";")
        out.append(sel + "{" + ";".join(_rust(_font(d), focus) if d.strip() else d for d in decls) + "}")
    out.append(css[pos:])
    return "".join(out)


if __name__ == "__main__":
    p = KIT / "course.css"
    before = p.read_text()
    after = house(before)
    p.write_text(after)
    print("course.css:", "changed" if after != before else "already in house style")
