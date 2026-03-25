from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from pdfto.cli import Format, _collect_pdfs, _ext_for, _resolve_output, app

runner = CliRunner()


# ---------------------------------------------------------------------------
# _ext_for
# ---------------------------------------------------------------------------


class TestExtFor:
    def test_markdown_returns_md(self):
        assert _ext_for(Format.markdown) == ".md"

    def test_text_returns_txt(self):
        assert _ext_for(Format.text) == ".txt"


# ---------------------------------------------------------------------------
# _collect_pdfs
# ---------------------------------------------------------------------------


class TestCollectPdfs:
    def test_single_pdf_path_returned(self, tmp_path):
        p = tmp_path / "doc.pdf"
        p.touch()
        assert _collect_pdfs([p]) == [p]

    def test_directory_expands_recursively(self, pdf_dir):
        result = _collect_pdfs([pdf_dir])
        assert len(result) == 2
        assert all(p.suffix == ".pdf" for p in result)

    def test_non_pdf_file_skipped(self, tmp_path):
        txt = tmp_path / "file.txt"
        txt.touch()
        result = _collect_pdfs([txt])
        assert result == []

    def test_mixed_input_returns_only_pdfs(self, tmp_path):
        pdf = tmp_path / "doc.pdf"
        txt = tmp_path / "note.txt"
        pdf.touch()
        txt.touch()
        result = _collect_pdfs([pdf, txt])
        assert result == [pdf]

    def test_empty_directory_returns_empty(self, tmp_path):
        d = tmp_path / "empty"
        d.mkdir()
        assert _collect_pdfs([d]) == []


# ---------------------------------------------------------------------------
# _resolve_output
# ---------------------------------------------------------------------------


class TestResolveOutput:
    def test_none_output_returns_sibling_with_new_extension(self, tmp_path):
        pdf = tmp_path / "doc.pdf"
        result = _resolve_output(pdf, None, Format.markdown, many_inputs=False)
        assert result == tmp_path / "doc.md"

    def test_dash_output_returns_none_for_stdout(self, tmp_path):
        pdf = tmp_path / "doc.pdf"
        result = _resolve_output(pdf, Path("-"), Format.markdown, many_inputs=False)
        assert result is None

    def test_existing_dir_output_appends_filename(self, tmp_path):
        pdf = tmp_path / "doc.pdf"
        out_dir = tmp_path / "out"
        out_dir.mkdir()
        result = _resolve_output(pdf, out_dir, Format.text, many_inputs=False)
        assert result == out_dir / "doc.txt"

    def test_no_suffix_many_inputs_creates_dir_and_returns_path(self, tmp_path):
        pdf = tmp_path / "doc.pdf"
        out_dir = tmp_path / "newdir"
        result = _resolve_output(pdf, out_dir, Format.markdown, many_inputs=True)
        assert out_dir.is_dir()
        assert result == out_dir / "doc.md"

    def test_explicit_file_path_returned_unchanged(self, tmp_path):
        pdf = tmp_path / "doc.pdf"
        explicit = tmp_path / "output.md"
        result = _resolve_output(pdf, explicit, Format.markdown, many_inputs=False)
        assert result == explicit


# ---------------------------------------------------------------------------
# convert command  (via CliRunner)
# ---------------------------------------------------------------------------


class TestConvertCommand:
    def test_no_format_flag_exits_1(self, minimal_pdf):
        result = runner.invoke(app, [str(minimal_pdf)])
        assert result.exit_code == 1

    def test_both_format_flags_exits_1(self, minimal_pdf):
        result = runner.invoke(app, ["--markdown", "--text", str(minimal_pdf)])
        assert result.exit_code == 1

    def test_version_flag_prints_version_and_exits_0(self):
        result = runner.invoke(app, ["--version"])
        assert result.exit_code == 0
        assert "pdfto" in result.output

    def test_no_valid_pdfs_exits_1(self, tmp_path):
        txt = tmp_path / "file.txt"
        txt.touch()
        result = runner.invoke(app, ["--markdown", str(txt)])
        assert result.exit_code == 1

    def test_single_pdf_markdown_creates_md_file(self, minimal_pdf):
        result = runner.invoke(app, ["--markdown", str(minimal_pdf)])
        assert result.exit_code == 0
        assert minimal_pdf.with_suffix(".md").exists()

    def test_single_pdf_text_to_stdout(self, minimal_pdf):
        result = runner.invoke(app, ["--text", "-o", "-", str(minimal_pdf)])
        assert result.exit_code == 0
        assert len(result.output) > 0

    def test_skip_existing_output_without_force(self, minimal_pdf):
        existing = minimal_pdf.with_suffix(".md")
        existing.write_text("original", encoding="utf-8")
        result = runner.invoke(app, ["--markdown", str(minimal_pdf)])
        assert result.exit_code == 0
        assert existing.read_text(encoding="utf-8") == "original"

    def test_force_overwrites_existing_output(self, minimal_pdf):
        existing = minimal_pdf.with_suffix(".md")
        existing.write_text("original", encoding="utf-8")
        result = runner.invoke(app, ["--markdown", "--force", str(minimal_pdf)])
        assert result.exit_code == 0
        assert existing.read_text(encoding="utf-8") != "original"
