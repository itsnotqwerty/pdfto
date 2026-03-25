from __future__ import annotations

from pathlib import Path

from pdfto.models import Block, Document, Page, TextSpan


def test_textspan_stores_all_fields():
    span = TextSpan(
        text="hello", font_size=14.0, is_bold=True, is_italic=False, is_mono=False
    )
    assert span.text == "hello"
    assert span.font_size == 14.0
    assert span.is_bold is True
    assert span.is_italic is False
    assert span.is_mono is False


def test_block_text_single_span():
    block = Block(
        kind="paragraph", spans=[TextSpan("hello", 12.0, False, False, False)]
    )
    assert block.text == "hello"


def test_block_text_multiple_spans():
    spans = [
        TextSpan("hello", 12.0, False, False, False),
        TextSpan(" ", 12.0, False, False, False),
        TextSpan("world", 12.0, False, False, False),
    ]
    block = Block(kind="paragraph", spans=spans)
    assert block.text == "hello world"


def test_block_text_empty_spans():
    block = Block(kind="paragraph", spans=[])
    assert block.text == ""


def test_document_stores_source_path_and_pages():
    path = Path("/some/file.pdf")
    doc = Document(source_path=path, pages=[])
    assert doc.source_path == path
    assert doc.pages == []
