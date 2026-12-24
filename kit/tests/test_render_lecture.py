"""Tests for the kit's Markdown reader and lecture page, one per fixed bug.

    python3 -m unittest discover -s kit/tests        (from the repository root; needs only Python)

Maths renders with KaTeX when Node is installed and falls back to <code> when it is not; the tests accept either.
"""
import ast, re, sys, unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT))
import render_lecture as R  # noqa: E402


def blocks(md):
    return R._blocks(md.splitlines())[0]


def page(doc_md, course=None):
    return R.render_lecture(R.parse_markdown(doc_md), "../kit", course or {"title": "Course", "mark": "c."})


DOC = """---
lecture: 3
question: Why does the plan fail?
answer: Because the model is wrong.
---
{top}
# why: The reason
{why}

# idea: First idea
point: The point.
Some text.
"""


class Titles(unittest.TestCase):
    def test_hash_title_before_sections_is_the_page_title(self):
        doc = R.parse_markdown(DOC.format(top="# Plans that break", why="Words."))
        self.assertEqual(doc["title"], "Plans that break")
        self.assertIn("Plans that break", page(DOC.format(top="# Plans that break", why="Words.")))

    def test_hash_heading_inside_a_section_is_kept(self):
        doc = R.parse_markdown(DOC.format(top="", why="# The model\nWords."))
        self.assertEqual(doc["why"]["blocks"][0], {"type": "h", "level": 2, "text": "The model"})

    def test_unknown_hash_word_does_not_swallow_its_section(self):
        doc = R.parse_markdown(DOC.format(top="", why="Before.\n# Introduction\nAfter."))
        texts = [b.get("text") for b in doc["why"]["blocks"]]
        self.assertEqual(texts, ["Before.", "Introduction", "After."])

    def test_section_kinds_still_open_sections(self):
        doc = R.parse_markdown(DOC.format(top="", why="Words."))
        self.assertEqual(doc["why"]["heading"], "The reason")
        self.assertEqual(len(doc["ideas"]), 1)


class Images(unittest.TestCase):
    def test_image_on_its_own_line_is_a_figure(self):
        b = blocks('![A pendulum](img/pendulum.png "The cart and pole")')
        self.assertEqual(b, [{"type": "img", "alt": "A pendulum", "src": "img/pendulum.png", "caption": "The cart and pole"}])
        html = R.block_html(b[0])
        self.assertIn('<img src="img/pendulum.png" alt="A pendulum"', html)
        self.assertIn("<figcaption>The cart and pole</figcaption>", html)

    def test_inline_image_is_an_img_not_a_link(self):
        html = R.inline("See ![the plot](plot.svg) here.")
        self.assertIn('<img src="plot.svg" alt="the plot"', html)
        self.assertNotIn("!<a", html)


class Maths(unittest.TestCase):
    def test_dollar_maths_inline(self):
        html = R.inline("The cost is $x^2 + 1$ here.")
        self.assertNotIn("$", html)
        self.assertTrue("katex" in html or "<code>x^2 + 1</code>" in html, html)

    def test_money_is_left_alone(self):
        self.assertEqual(R.inline("It costs $5 and $10."), "It costs $5 and $10.")

    def test_display_maths_one_line(self):
        self.assertEqual(blocks("$$ \\frac{a}{b} $$"), [{"type": "eq", "tex": "\\frac{a}{b}"}])

    def test_display_maths_over_lines(self):
        self.assertEqual(blocks("$$\nx = 1\n+ 2\n$$\nAfter."), [{"type": "eq", "tex": "x = 1 + 2"}, {"type": "p", "text": "After."}])


class NestedLists(unittest.TestCase):
    def test_nested_bullets_stay_nested(self):
        b = blocks("- one\n  - one a\n  - one b\n- two")
        self.assertEqual(b, [{"type": "list", "items": [
            {"text": "one", "children": {"type": "list", "items": ["one a", "one b"]}}, "two"]}])
        html = R.block_html(b[0])
        self.assertEqual(html, "<ul><li>one<ul><li>one a</li><li>one b</li></ul></li><li>two</li></ul>")

    def test_numbered_list_with_bullets_under_it(self):
        b = blocks("1. first\n   - detail\n2. second")
        self.assertEqual(b[0]["type"], "olist")
        self.assertEqual(R.block_html(b[0]), "<ol><li>first<ul><li>detail</li></ul></li><li>second</li></ol>")

    def test_three_levels_and_back(self):
        b = blocks("- a\n  - b\n    - c\n- d")
        self.assertEqual(R.block_html(b[0]), "<ul><li>a<ul><li>b<ul><li>c</li></ul></li></ul></li><li>d</li></ul>")

    def test_flat_list_and_continuation_unchanged(self):
        self.assertEqual(blocks("- one\n  more\n- two"), [{"type": "list", "items": ["one more", "two"]}])

    def test_bullets_then_numbers_are_two_lists(self):
        self.assertEqual([x["type"] for x in blocks("- a\n1. b")], ["list", "olist"])


class PageWord(unittest.TestCase):
    MD = DOC.format(top="", why="Words.")

    def test_default_is_lecture(self):
        html = page(self.MD)
        self.assertIn("Lecture 3", html)
        self.assertIn("Why this lecture", html)

    def test_course_can_name_its_pages(self):
        html = page(self.MD, {"title": "Seminar", "mark": "s.", "unit": "Session"})
        self.assertNotIn("Lecture", html)
        self.assertIn("Session 3", html)
        self.assertIn("Why this session", html)

    def test_page_without_a_number(self):
        doc = R.parse_markdown(self.MD.replace("lecture: 3\n", ""))
        html = R.render_lecture(doc, "../kit", {"title": "Summit", "unit": "Talk"})
        self.assertNotIn("Talk 0", html)
        self.assertIn("<title>Talk:", html)


class Python311(unittest.TestCase):
    def test_kit_python_parses_as_3_11(self):
        """CI runs Python 3.11, where an f-string may not hold a backslash (allowed only from 3.12)."""
        for f in list(KIT.glob("*.py")) + list(KIT.glob("tools/*.py")) + list(KIT.glob("demo/*.py")):
            with self.subTest(f.name):
                for node in ast.walk(ast.parse(f.read_text())):
                    if isinstance(node, ast.JoinedStr):
                        for v in node.values:
                            if isinstance(v, ast.FormattedValue):
                                src = ast.get_source_segment(f.read_text(), v.value) or ""
                                self.assertNotIn("\\", src, f"{f.name}:{node.lineno}: backslash inside an f-string")


class PhoneRows(unittest.TestCase):
    def test_row_number_keeps_its_column(self):
        css = (KIT / "course.css").read_text()
        rule = next(ln for ln in css.splitlines() if ln.startswith("@media (max-width:700px){.ck-row{"))
        self.assertIn(".ck-row span:not(.rs-n){grid-column:2}", rule)
        self.assertNotIn(".ck-row span{grid-column:2}", rule)


if __name__ == "__main__":
    unittest.main()
