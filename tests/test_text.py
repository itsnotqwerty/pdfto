from __future__ import annotations

from pathlib import Path

import pytest

from pdfto.formats.text import _render_block, convert
from pdfto.models import Block, Document, Page, TextSpan


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _span(text: str) -> TextSpan:
    return TextSpan(
        text=text, font_size=12.0, is_bold=False, is_italic=False, is_mono=False
    )


def _block(kind: str, text: str) -> Block:
    return Block(kind=kind, spans=[_span(text)])  # type: ignore


def _doc(*page_block_lists: list[Block]) -> Document:
    doc = Document(source_path=Path("test.pdf"))
    for i, blocks in enumerate(page_block_lists, start=1):
        page = Page(number=i)
        page.blocks.extend(blocks)
        doc.pages.append(page)
    return doc


# ---------------------------------------------------------------------------
# _render_block
# ---------------------------------------------------------------------------


class TestRenderBlock:
    def test_heading_1_underline_equals(self):
        result = _render_block(_block("heading_1", "Title"))
        assert result == "Title\n" + "=" * len("Title")

    def test_heading_2_underline_dash(self):
        result = _render_block(_block("heading_2", "Title"))
        assert result == "Title\n" + "-" * len("Title")

    def test_heading_3_underline_tilde(self):
        result = _render_block(_block("heading_3", "Title"))
        assert result == "Title\n" + "~" * len("Title")

    def test_code_single_line_indented_four_spaces(self):
        result = _render_block(_block("code", "x = 1"))
        assert result == "    x = 1"

    def test_code_multiline_each_line_indented(self):
        result = _render_block(_block("code", "line1\nline2"))
        assert result == "    line1\n    line2"

    def test_paragraph_returns_stripped_text(self):
        result = _render_block(_block("paragraph", "  hello  "))
        assert result == "hello"

    def test_empty_block_returns_empty_string(self):
        block = Block(kind="paragraph", spans=[_span("")])
        assert _render_block(block) == ""


# ---------------------------------------------------------------------------
# convert
# ---------------------------------------------------------------------------


class TestConvert:
    def test_single_page_blocks_joined_by_double_newline(self):
        doc = _doc([_block("paragraph", "one"), _block("paragraph", "two")])
        assert "one\n\ntwo" in convert(doc)

    def test_multi_page_no_hr_separator(self):
        b = _block("paragraph", "text")
        result = convert(_doc([b], [b]))
        assert "---" not in result
        assert result.count("text") == 2

    def test_output_always_ends_with_newline(self):
        doc = _doc([_block("paragraph", "x")])
        assert convert(doc).endswith("\n")
