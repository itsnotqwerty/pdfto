from __future__ import annotations

from pathlib import Path

import pytest

from pdfto.formats.markdown import _render_block, _render_span, convert
from pdfto.models import Block, Document, Page, TextSpan


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _span(text: str, *, bold=False, italic=False, mono=False) -> TextSpan:
    return TextSpan(
        text=text, font_size=12.0, is_bold=bold, is_italic=italic, is_mono=mono
    )


def _doc(*page_block_lists: list[Block]) -> Document:
    """Build a Document with one Page per argument."""
    doc = Document(source_path=Path("test.pdf"))
    for i, blocks in enumerate(page_block_lists, start=1):
        page = Page(number=i)
        page.blocks.extend(blocks)
        doc.pages.append(page)
    return doc


# ---------------------------------------------------------------------------
# _render_span
# ---------------------------------------------------------------------------


class TestRenderSpan:
    def test_plain_text_unchanged(self):
        assert _render_span(_span("hello")) == "hello"

    def test_mono_wrapped_in_backticks(self):
        assert _render_span(_span("code", mono=True)) == "`code`"

    def test_bold_wrapped_in_double_stars(self):
        assert _render_span(_span("word", bold=True)) == "**word**"

    def test_italic_wrapped_in_underscores(self):
        assert _render_span(_span("word", italic=True)) == "_word_"

    def test_bold_and_italic(self):
        assert _render_span(_span("word", bold=True, italic=True)) == "**_word_**"


# ---------------------------------------------------------------------------
# _render_block
# ---------------------------------------------------------------------------


class TestRenderBlock:
    def test_code_block_fenced(self):
        block = Block(kind="code", spans=[_span("x = 1\ny = 2")])
        assert _render_block(block) == "```\nx = 1\ny = 2\n```"

    def test_heading_1_prefix(self):
        block = Block(kind="heading_1", spans=[_span("Title")])
        assert _render_block(block) == "# Title"

    def test_heading_2_prefix(self):
        block = Block(kind="heading_2", spans=[_span("Title")])
        assert _render_block(block) == "## Title"

    def test_heading_3_prefix(self):
        block = Block(kind="heading_3", spans=[_span("Title")])
        assert _render_block(block) == "### Title"

    def test_paragraph_renders_mixed_spans(self):
        block = Block(
            kind="paragraph",
            spans=[_span("plain"), _span("bold", bold=True), _span("end")],
        )
        assert _render_block(block) == "plain**bold**end"


# ---------------------------------------------------------------------------
# convert
# ---------------------------------------------------------------------------


class TestConvert:
    def test_single_page_single_block(self):
        doc = _doc([Block(kind="paragraph", spans=[_span("Hello")])])
        assert convert(doc) == "Hello\n"

    def test_multi_page_separator_is_hr(self):
        b = Block(kind="paragraph", spans=[_span("text")])
        result = convert(_doc([b], [b]))
        assert "\n\n---\n\n" in result

    def test_whitespace_only_block_excluded(self):
        blocks = [
            Block(kind="paragraph", spans=[_span("   ")]),
            Block(kind="paragraph", spans=[_span("real")]),
        ]
        result = convert(_doc(blocks))
        assert "real" in result
        assert "   " not in result.strip()

    def test_output_always_ends_with_newline(self):
        doc = _doc([Block(kind="paragraph", spans=[_span("x")])])
        assert convert(doc).endswith("\n")
