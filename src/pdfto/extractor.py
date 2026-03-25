from __future__ import annotations

from collections import Counter
from pathlib import Path

import fitz  # PyMuPDF

from .models import Block, Document, Page, TextSpan

_MONO_KEYWORDS = (
    "courier",
    "mono",
    "code",
    "fixed",
    "typewriter",
    "consolas",
    "inconsolata",
)


def _is_mono_font(font_name: str) -> bool:
    lower = font_name.lower()
    return any(kw in lower for kw in _MONO_KEYWORDS)


def _heading_kind(size: float, body_size: float) -> str:
    ratio = size / body_size if body_size else 1.0
    if ratio >= 1.8:
        return "heading_1"
    if ratio >= 1.4:
        return "heading_2"
    if ratio >= 1.15:
        return "heading_3"
    return "paragraph"


def _parse_span(span: dict) -> dict:
    flags = span.get("flags", 0)
    font = span.get("font", "")
    return {
        "text": span.get("text", ""),
        "size": round(span.get("size", 12.0), 1),
        # PyMuPDF flag bits: 4 = bold, 1 = italic, 3 = monospaced
        "is_bold": bool(flags & (1 << 4)),
        "is_italic": bool(flags & (1 << 1)),
        "is_mono": _is_mono_font(font) or bool(flags & (1 << 3)),
    }


def extract(path: Path) -> Document:
    doc_fitz = fitz.open(str(path))

    # --- Pass 1: collect font sizes; group spans by physical PDF line ---
    all_sizes: list[float] = []
    # raw_pages: each page = list of lines; each line = list of parsed span dicts
    raw_pages: list[list[list[dict]]] = []

    for page in doc_fitz:
        page_lines: list[list[dict]] = []
        page_dict = page.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
        for block in page_dict.get("blocks", []):  # type: ignore
            if block.get("type") != 0:  # 0 = text block
                continue
            for line in block.get("lines", []):
                line_spans: list[dict] = []
                for span in line.get("spans", []):
                    if not span.get("text", "").strip():
                        continue
                    parsed = _parse_span(span)
                    all_sizes.append(parsed["size"])
                    line_spans.append(parsed)
                if line_spans:
                    page_lines.append(line_spans)
        raw_pages.append(page_lines)

    body_size = Counter(all_sizes).most_common(1)[0][0] if all_sizes else 12.0

    # --- Pass 2: build Document model from line-grouped spans ---
    document = Document(source_path=path)

    for page_num, page_lines in enumerate(raw_pages, start=1):
        page = Page(number=page_num)
        pending_code_lines: list[str] = []

        def flush_code() -> None:
            if pending_code_lines:
                code_text = "\n".join(pending_code_lines)
                block = Block(
                    kind="code",
                    spans=[TextSpan(code_text, body_size, False, False, True)],
                )
                page.blocks.append(block)  # type: ignore
                pending_code_lines.clear()

        for line_spans in page_lines:
            # A line is "code" if all its spans are monospaced
            all_mono = all(s["is_mono"] for s in line_spans)
            if all_mono:
                pending_code_lines.append(
                    "".join(s["text"] for s in line_spans).rstrip()
                )
                continue

            flush_code()

            # Determine block kind from the dominant (largest) font size in the line
            dominant_size = max(s["size"] for s in line_spans)
            kind = _heading_kind(dominant_size, body_size)

            spans = [
                TextSpan(
                    text=s["text"],
                    font_size=s["size"],
                    is_bold=s["is_bold"],
                    is_italic=s["is_italic"],
                    is_mono=s["is_mono"],
                )
                for s in line_spans
            ]
            page.blocks.append(Block(kind=kind, spans=spans))  # type: ignore[arg-type]

        flush_code()
        document.pages.append(page)

    doc_fitz.close()
    return document
