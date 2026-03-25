from __future__ import annotations

from ..models import Block, Document, TextSpan

_HEADING_PREFIX = {
    "heading_1": "# ",
    "heading_2": "## ",
    "heading_3": "### ",
}


def _render_span(span: TextSpan) -> str:
    text = span.text
    if span.is_mono:
        return f"`{text}`"
    if span.is_bold and span.is_italic:
        return f"**_{text}_**"
    if span.is_bold:
        return f"**{text}**"
    if span.is_italic:
        return f"_{text}_"
    return text


def _render_block(block: Block) -> str:
    if block.kind == "code":
        return f"```\n{block.text}\n```"

    if block.kind in _HEADING_PREFIX:
        prefix = _HEADING_PREFIX[block.kind]
        return prefix + block.text.strip()

    # paragraph — render spans individually
    return "".join(_render_span(s) for s in block.spans)


def convert(document: Document) -> str:
    page_parts: list[str] = []

    for page in document.pages:
        block_parts: list[str] = []
        for block in page.blocks:
            rendered = _render_block(block)
            if rendered.strip():
                block_parts.append(rendered)
        page_parts.append("\n\n".join(block_parts))

    return "\n\n---\n\n".join(page_parts).strip() + "\n"
