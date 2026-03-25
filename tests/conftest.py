"""Shared pytest fixtures that build minimal in-memory PDFs using PyMuPDF."""

from __future__ import annotations

import pytest
import fitz  # PyMuPDF


@pytest.fixture
def minimal_pdf(tmp_path):
    """Single-page PDF with one line of 12pt body text."""
    path = tmp_path / "minimal.pdf"
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 100), "Hello world", fontsize=12)
    doc.save(str(path))
    doc.close()
    return path


@pytest.fixture
def structured_pdf(tmp_path):
    """Single-page PDF with a 24pt heading, two 12pt body lines, and one Courier code line.

    Font-size distribution: 12pt × 3, 24pt × 1  →  body_size = 12.0
    Heading ratio: 24 / 12 = 2.0  →  heading_1
    Courier line: is_mono via font name  →  code block
    """
    path = tmp_path / "structured.pdf"
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 72), "Big Heading", fontsize=24)
    page.insert_text((50, 144), "Body text one", fontsize=12)
    page.insert_text((50, 180), "Body text two", fontsize=12)
    page.insert_text((50, 216), "code_snippet", fontsize=12, fontname="cour")
    doc.save(str(path))
    doc.close()
    return path


@pytest.fixture
def two_page_pdf(tmp_path):
    """Two-page PDF, each page with one 12pt body line."""
    path = tmp_path / "two_page.pdf"
    doc = fitz.open()
    page1 = doc.new_page()
    page1.insert_text((50, 100), "Page one text", fontsize=12)
    page2 = doc.new_page()
    page2.insert_text((50, 100), "Page two text", fontsize=12)
    doc.save(str(path))
    doc.close()
    return path


@pytest.fixture
def pdf_dir(tmp_path):
    """Directory containing two minimal PDFs: a.pdf and b.pdf."""
    d = tmp_path / "pdfs"
    d.mkdir()
    for name in ("a.pdf", "b.pdf"):
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((50, 100), f"Content of {name}", fontsize=12)
        doc.save(str(d / name))
        doc.close()
    return d
