from __future__ import annotations

from ..models import Block, Document

_HEADING_UNDERLINE = {
    "heading_1": "=",
    "heading_2": "-",
    "heading_3": "~",
}


def _render_block(block: Block) -> str:
    text = block.text.strip()
    if not text:
        return ""

    if block.kind in _HEADING_UNDERLINE:
        underline_char = _HEADING_UNDERLINE[block.kind]
        return f"{text}\n{underline_char * len(text)}"

    if block.kind == "code":
        indented = "\n".join("    " + line for line in text.splitlines())
        return indented

    return text


def convert(document: Document) -> str:
    page_parts: list[str] = []

    for page in document.pages:
        block_parts: list[str] = []
        for block in page.blocks:
            rendered = _render_block(block)
            if rendered.strip():
                block_parts.append(rendered)
        page_parts.append("\n\n".join(block_parts))

    return "\n\n".join(page_parts).strip() + "\n"
