"""Tests for the kit's glyphs and the check-yourself reveals.

    python3 -m unittest discover -s kit/tests        (from the repository root)

The layout test needs Playwright and a Chromium; it is skipped when neither can be found.
"""
import glob, re, unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
INKS = ("#2b2622", "#3a2e26")   # --ink and --espresso in light mode: hard-coded, they vanish in dark mode


class Glyphs(unittest.TestCase):
    def test_no_glyph_hard_codes_an_ink_colour(self):
        """Glyphs are inlined into pages, so ink is currentColor and follows the page's text colour (dark mode too)."""
        bad = [f"{f.relative_to(KIT)}: {c}" for f in sorted((KIT / "glyphs").rglob("*.svg"))
               for c in INKS if c in f.read_text().lower()]
        self.assertEqual(bad, [], "glyphs with a hard-coded ink colour")

    def test_more_glyphs_inherit_their_colour(self):
        """The ink is currentColor, so no rule may pin .kit-glyph-more back to --ink (dark icons on a dark header)."""
        css = (KIT / "course.css").read_text().replace(" ", "")
        self.assertNotIn(".kit-glyph-more{color:var(--ink)}", css)

    def test_stopwatch_is_an_outline_at_icon_size(self):
        svg = (KIT / "glyphs/more/stopwatch.svg").read_text()
        self.assertIn('viewBox="0 0 24 24"', svg)
        self.assertIn('fill="none"', svg)
        self.assertIn('stroke="currentColor"', svg)
        self.assertEqual(re.findall(r'fill="(?!none)[^"]*"', svg), [], "a filled shape shows as a dot at icon size")

    def test_glyph_list_matches_the_files(self):
        import json
        for g in json.loads((KIT / "glyphs/more.json").read_text()):
            with self.subTest(g["name"]):
                svg = (KIT / "glyphs" / g["file"]).read_text()
                self.assertIn(f'viewBox="{g["viewBox"]}"', svg)

    def test_ink_glyphs_use_current_color(self):
        self.assertIn('stroke="currentColor"', (KIT / "glyphs/more/ruler.svg").read_text())


PAGE = """<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>{css}</style></head><body><main style="padding:0 16px">
<header id="dark" style="background:#2B2622;color:#F3EDE2;padding:8px"><span class="ic" style="display:inline-block;width:24px">{glyph}</span></header>
<details class="ck-reveal" id="plain"><summary><span>Open transfer rubric: which of the four checks would catch a model that copies the answer key?</span></summary><div>The second.</div></details>
<details class="ck-reveal" id="numbered"><summary><span class="rs-n">1</span><span>Which of the four checks would catch a model that copies the answer key?</span></summary><div>The second.</div></details>
</main></body></html>"""


def _browser(p):
    try:
        return p.chromium.launch()
    except Exception:
        for exe in glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"):
            return p.chromium.launch(executable_path=exe)
        raise


class Reveal(unittest.TestCase):
    def test_summary_without_a_number_fits_a_phone(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Playwright is not installed")
        css = "".join((KIT / n).read_text() for n in ("tokens.css", "boards.css", "course.css"))
        css = re.sub(r"url\([^)]*\)", "none", css)      # fonts are not needed to measure the layout
        with sync_playwright() as p:
            try:
                b = _browser(p)
            except Exception as e:
                self.skipTest(f"no Chromium: {e}")
            for width in (390, 1280):
                pg = b.new_page(viewport={"width": width, "height": 800})
                pg.set_content(PAGE.format(css=css, glyph=(KIT / "glyphs/more/ruler.svg").read_text()))
                with self.subTest(width=width):
                    self.assertLessEqual(pg.evaluate("document.documentElement.scrollWidth"), width)
                    for sid in ("plain", "numbered"):
                        over = pg.evaluate(f"""(() => {{ const s = document.querySelector('#{sid} summary'); const r = s.getBoundingClientRect();
                            const t = s.querySelector('span:not(.rs-n)').getBoundingClientRect();
                            return {{right: r.right, text: t.width, page: document.documentElement.clientWidth}}; }})()""")
                        self.assertLessEqual(over["right"], over["page"], sid)
                        self.assertGreater(over["text"], 150, f"{sid}: the question text is squeezed into {over['text']:.0f} px")
                pg.close()
            pg = b.new_page()
            pg.set_content(PAGE.format(css=css, glyph=(KIT / "glyphs/more/ruler.svg").read_text()))
            stroke = pg.evaluate("getComputedStyle(document.querySelector('#dark svg')).stroke")
            self.assertEqual(stroke, "rgb(243, 237, 226)", "a glyph in a dark header takes the header's light text colour")
            b.close()


if __name__ == "__main__":
    unittest.main()
