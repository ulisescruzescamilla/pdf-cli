# pdf-cli

A CLI tool for PDF manipulation built on [PyMuPDF](https://pymupdf.readthedocs.io/).

## Install

```sh
uv sync
```

## Usage

Run via the wrapper script:

```sh
./pdf-tool.sh --help
```

### Commands

**`merge`** — Merge multiple PDFs into one.

```sh
./pdf-tool.sh merge --files file1.pdf file2.pdf --file_name output.pdf
```

`--file_name` is optional (defaults to `merged.pdf`).

**`cut`** — Not yet implemented (placeholder only).
