from __future__ import annotations

import sys
from enum import Enum
from pathlib import Path
from typing import Annotated, Optional

import typer

from . import __version__
from . import extractor
from .formats import markdown as fmt_markdown
from .formats import text as fmt_text

app = typer.Typer(
    name="pdfto",
    help="Convert PDF files to Markdown or plain text.",
    no_args_is_help=True,
)


class Format(str, Enum):
    markdown = "markdown"
    text = "text"


def _ext_for(fmt: Format) -> str:
    return ".md" if fmt == Format.markdown else ".txt"


def _format_document(pdf_path: Path, fmt: Format) -> str:
    doc = extractor.extract(pdf_path)
    if fmt == Format.markdown:
        return fmt_markdown.convert(doc)
    return fmt_text.convert(doc)


def _collect_pdfs(inputs: list[Path]) -> list[Path]:
    """Expand directories and validate that all paths are PDFs."""
    result: list[Path] = []
    for p in inputs:
        if p.is_dir():
            result.extend(sorted(p.rglob("*.pdf")))
        elif p.suffix.lower() == ".pdf":
            result.append(p)
        else:
            typer.echo(f"Warning: skipping non-PDF input: {p}", err=True)
    return result


def _resolve_output(
    pdf_path: Path,
    output: Optional[Path],
    fmt: Format,
    many_inputs: bool,
) -> Optional[Path]:
    """
    Return the destination Path or None for stdout.
    Raises typer.Exit if a directory output is given for a single file.
    """
    ext = _ext_for(fmt)

    if output is None:
        # Default: sibling file with new extension
        return pdf_path.with_suffix(ext)

    if str(output) == "-":
        return None  # stdout

    if output.is_dir() or (many_inputs and not output.suffix):
        # Output is a directory
        output.mkdir(parents=True, exist_ok=True)
        return output / pdf_path.with_suffix(ext).name

    # Explicit file path (single-file use)
    return output


def version_callback(value: bool) -> None:
    if value:
        typer.echo(f"pdfto {__version__}")
        raise typer.Exit()


@app.command()
def convert(
    inputs: Annotated[
        list[Path],
        typer.Argument(help="PDF file(s) or director(ies) to convert."),
    ],
    markdown: Annotated[
        bool,
        typer.Option("--markdown", help="Convert to Markdown (.md)."),
    ] = False,
    text: Annotated[
        bool,
        typer.Option("--text", help="Convert to plain text (.txt)."),
    ] = False,
    output: Annotated[
        Optional[Path],
        typer.Option("-o", "--output", help="Output file, directory, or '-' for stdout."),
    ] = None,
    force: Annotated[
        bool,
        typer.Option("--force", help="Overwrite existing output files."),
    ] = False,
    quiet: Annotated[
        bool,
        typer.Option("--quiet", "-q", help="Suppress progress messages."),
    ] = False,
    version: Annotated[
        Optional[bool],
        typer.Option("--version", callback=version_callback, is_eager=True, help="Show version and exit."),
    ] = None,
) -> None:
    # --- Validate format flags ---
    if markdown and text:
        typer.echo("Error: --markdown and --text are mutually exclusive.", err=True)
        raise typer.Exit(code=1)
    if not markdown and not text:
        typer.echo("Error: specify --markdown or --text.", err=True)
        raise typer.Exit(code=1)

    fmt = Format.markdown if markdown else Format.text

    # --- Collect PDF files ---
    pdf_files = _collect_pdfs(inputs)
    if not pdf_files:
        typer.echo("Error: no PDF files found.", err=True)
        raise typer.Exit(code=1)

    many = len(pdf_files) > 1 or (len(inputs) == 1 and inputs[0].is_dir())

    # Validate: can't write multiple files to a single file output
    if many and output is not None and str(output) != "-" and output.suffix:
        typer.echo("Error: use a directory (or omit -o) when converting multiple files.", err=True)
        raise typer.Exit(code=1)

    errors = 0
    for pdf_path in pdf_files:
        dest = _resolve_output(pdf_path, output, fmt, many)

        if dest is not None and dest.exists() and not force:
            typer.echo(f"Skipping {pdf_path.name}: output already exists. Use --force to overwrite.", err=True)
            continue

        try:
            result = _format_document(pdf_path, fmt)
        except Exception as exc:
            typer.echo(f"Error processing {pdf_path}: {exc}", err=True)
            errors += 1
            continue

        if dest is None:
            sys.stdout.write(result)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(result, encoding="utf-8")
            if not quiet:
                typer.echo(f"{pdf_path} → {dest}")

    if errors:
        raise typer.Exit(code=1)
