# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Repository status

- The project is currently in its initial setup phase and contains only `README.md` with high-level goals.
- There is no implementation code, build system, or test setup checked in yet. Future changes should extend this file with concrete commands and architecture details as they are added.

## Project overview

- This repository is intended to host an MCP (Model Context Protocol) server that converts `.xlsx` spreadsheet files into Markdown (`.md`).
- Planned capabilities (from `README.md`):
  - Accept `.xlsx` input via MCP tooling.
  - Parse worksheets, rows, and cells into a structured internal representation.
  - Emit clean, readable Markdown tables with appropriate formatting.
  - Provide options for selecting sheets, ranges, and formatting styles.

## Commands (to be defined)

No build, lint, or test tooling is currently present in the repository (no `package.json`, `pyproject.toml`, `Makefile`, etc.).

When implementation code and tooling are added, update this section with:
- How to install dependencies.
- How to run the server in development.
- How to run the full test suite.
- How to run a single test (with an example command for the chosen test framework).
- Any linting/formatting commands that should be used before committing changes.

## Intended high-level architecture (future guidance)

The following describes the likely "big picture" architecture implied by the README and can guide future structure. Update this section once concrete modules/files exist.

- **MCP server layer**
  - Exposes the MCP interface (transport, request/response schema, tool definitions).
  - Handles requests to convert specified `.xlsx` content (by path, handle, or stream) into Markdown.

- **XLSX ingestion and parsing**
  - Responsible for loading `.xlsx` workbooks and iterating over worksheets, rows, and cells.
  - Should isolate any library-specific logic (e.g., Python, Node, or other XLSX libraries) behind a small, well-typed interface.

- **Internal tabular model**
  - A neutral, in-memory representation of workbooks/sheets (e.g., `Workbook`, `Sheet`, `Row`, `Cell` types).
  - Decouples XLSX details from Markdown rendering and other output formats.

- **Markdown rendering**
  - Converts the internal tabular model into clean, readable Markdown tables.
  - Should encapsulate formatting rules (alignment, escaping special characters, headers, etc.) so that they can be tested independently from XLSX parsing.

- **Selection and formatting options**
  - Logic for selecting sheets and ranges (e.g., specific sheet names/indexes, A1-style ranges, or entire sheets).
  - User-facing configuration for formatting styles (e.g., whether to include header rows, how to handle empty cells, maximum column widths).

## Existing rules and documentation

- There is no `WARP.md` prior to this file.
- No CLAUDE, Cursor, or GitHub Copilot instruction files are present in the repository.
- All currently documented behavior and goals come from `README.md`; check that file first when evolving architecture or adding new capabilities.
