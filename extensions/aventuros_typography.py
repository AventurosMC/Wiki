"""Python-Markdown extension applying French spacing rules to the rendered text.

The ordinary space a writer types before ``; ! ?`` becomes a narrow no-break
space, and the one before ``:`` or inside ``« »`` a no-break space, so that the
browser never wraps a line between a word and its punctuation. Only existing
spaces are replaced: ``https://`` or ``10:30`` stay untouched.
"""

import re
import xml.etree.ElementTree as etree

from markdown import Markdown
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

NBSP = " "
NNBSP = " "

# Only ordinary whitespace: a no-break space typed by the writer is kept as is
_SPACE = r"[ \t\n]+"
_RULES = [
    (re.compile(_SPACE + r"([;!?])"), NNBSP + r"\1"),
    (re.compile(_SPACE + r"([:»])"), NBSP + r"\1"),
    (re.compile(r"«" + _SPACE), "«" + NBSP),
]

# Their content is literal text, where a changed space would be a changed meaning
_SKIPPED_TAGS = {"code", "kbd", "pre", "samp", "script", "style"}


def apply_rules(text: str) -> str:
    for pattern, replacement in _RULES:
        text = pattern.sub(replacement, text)
    return text


class FrenchTypographyTreeprocessor(Treeprocessor):
    def run(self, root: etree.Element) -> None:
        self._process(root)

    def _process(self, element: etree.Element) -> None:
        if element.tag in _SKIPPED_TAGS:
            return
        if element.text:
            element.text = apply_rules(element.text)
        for child in element:
            self._process(child)
            # The tail follows the child, so it is outside a skipped element
            if child.tail:
                child.tail = apply_rules(child.tail)


class FrenchTypographyExtension(Extension):
    def extendMarkdown(self, md: Markdown) -> None:
        # After inline (20), so that code spans are elements to skip, and
        # attr_list (8), so that `{ #id }` is already gone from headings. Before
        # toc (5), so that the table of contents shows the spaced titles: its
        # slugify normalizes them back to plain spaces, keeping the anchors.
        md.treeprocessors.register(FrenchTypographyTreeprocessor(md), "aventuros_typography", 6)


def makeExtension(**kwargs) -> FrenchTypographyExtension:  # noqa: N802
    return FrenchTypographyExtension(**kwargs)
