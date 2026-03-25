from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

BlockKind = Literal["paragraph", "heading_1", "heading_2", "heading_3", "code"]


@dataclass
class TextSpan:
    text: str
    font_size: float
    is_bold: bool
    is_italic: bool
    is_mono: bool


@dataclass
class Block:
    kind: BlockKind
    spans: list[TextSpan] = field(default_factory=list)

    @property
    def text(self) -> str:
        return "".join(s.text for s in self.spans)


@dataclass
class Page:
    number: int  # 1-based
    blocks: list[Block] = field(default_factory=list)


@dataclass
class Document:
    source_path: Path
    pages: list[Page] = field(default_factory=list)
