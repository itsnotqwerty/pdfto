from __future__ import annotations

import pytest

from pdfto import extractor
from pdfto.extractor import _heading_kind, _is_mono_font, _parse_span


# ---------------------------------------------------------------------------
# _is_mono_font
# ---------------------------------------------------------------------------


class TestIsMonoFont:
    def test_courier_is_mono(self):
        assert _is_mono_font("Courier") is True

    def test_dejavu_mono_is_mono(self):
        assert _is_mono_font("DejaVu Mono") is True

    def test_consolas_is_mono(self):
        assert _is_mono_font("Consolas") is True

    def test_inconsolata_is_mono(self):
        assert _is_mono_font("Inconsolata") is True

    def test_arial_is_not_mono(self):
        assert _is_mono_font("Arial") is False

    def test_times_new_roman_is_not_mono(self):
        assert _is_mono_font("Times New Roman") is False


# ---------------------------------------------------------------------------
# _heading_kind
# ---------------------------------------------------------------------------


class TestHeadingKind:
    def test_ratio_2_is_heading_1(self):
        assert _heading_kind(24.0, 12.0) == "heading_1"

    def test_ratio_1_8_boundary_is_heading_1(self):
        # 1.8 × 12 = 21.6, exactly at the >= 1.8 threshold
        assert _heading_kind(21.6, 12.0) == "heading_1"

    def test_ratio_1_4_is_heading_2(self):
        assert _heading_kind(16.8, 12.0) == "heading_2"

    def test_ratio_1_15_is_heading_3(self):
        assert _heading_kind(13.8, 12.0) == "heading_3"

    def test_ratio_1_0_is_paragraph(self):
        assert _heading_kind(12.0, 12.0) == "paragraph"

    def test_body_size_zero_does_not_raise(self):
        # ratio defaults to 1.0 when body_size is 0 (guard against ZeroDivisionError)
        assert _heading_kind(12.0, 0) == "paragraph"


# ---------------------------------------------------------------------------
# _parse_span
# ---------------------------------------------------------------------------


class TestParseSpan:
    def _span(self, text="hello", size=12.0, flags=0, font=""):
        return {"text": text, "size": size, "flags": flags, "font": font}

    def test_defaults_produce_all_false_flags(self):
        result = _parse_span(self._span())
        assert result["text"] == "hello"
        assert result["size"] == 12.0
        assert result["is_bold"] is False
        assert result["is_italic"] is False
        assert result["is_mono"] is False

    def test_flag_bit4_sets_bold(self):
        result = _parse_span(self._span(flags=1 << 4))  # 16
        assert result["is_bold"] is True

    def test_flag_bit1_sets_italic(self):
        result = _parse_span(self._span(flags=1 << 1))  # 2
        assert result["is_italic"] is True

    def test_flag_bit3_sets_mono(self):
        result = _parse_span(self._span(flags=1 << 3))  # 8
        assert result["is_mono"] is True

    def test_courier_font_name_sets_mono_without_flag(self):
        result = _parse_span(self._span(font="Courier", flags=0))
        assert result["is_mono"] is True


# ---------------------------------------------------------------------------
# extractor.extract  (integration — uses real fitz-built PDFs)
# ---------------------------------------------------------------------------


class TestExtract:
    def test_returns_document_with_correct_source_path(self, minimal_pdf):
        doc = extractor.extract(minimal_pdf)
        assert doc.source_path == minimal_pdf

    def test_single_page_pdf_produces_one_page(self, minimal_pdf):
        doc = extractor.extract(minimal_pdf)
        assert len(doc.pages) == 1

    def test_two_page_pdf_produces_two_pages(self, two_page_pdf):
        doc = extractor.extract(two_page_pdf)
        assert len(doc.pages) == 2

    def test_large_font_produces_heading_block(self, structured_pdf):
        doc = extractor.extract(structured_pdf)
        kinds = {block.kind for page in doc.pages for block in page.blocks}
        assert kinds & {"heading_1", "heading_2", "heading_3"}

    def test_courier_font_produces_code_block(self, structured_pdf):
        doc = extractor.extract(structured_pdf)
        kinds = [block.kind for page in doc.pages for block in page.blocks]
        assert "code" in kinds
