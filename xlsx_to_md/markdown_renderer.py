from __future__ import annotations

from typing import Iterable, List, Sequence

Row = Sequence[str]


def _compute_column_widths(rows: List[Row]) -> List[int]:
    if not rows:
        return []

    num_cols = max(len(r) for r in rows)
    widths = [0] * num_cols
    for r in rows:
        for i in range(num_cols):
            cell = r[i] if i < len(r) else ""
            widths[i] = max(widths[i], len(cell))
    return widths


def _format_row(cells: Row, widths: Sequence[int]) -> str:
    padded_cells = []
    for i, width in enumerate(widths):
        text = cells[i] if i < len(cells) else ""
        padded_cells.append(text.ljust(width))
    return "| " + " | ".join(padded_cells) + " |"


def to_markdown_table(rows: Iterable[Row]) -> str:
    """Render a 2D array of strings as a GitHub-flavored Markdown table.

    The first row is treated as the header if present. All rows are left-aligned
    by default. This function is deterministic and preserves the provided cell
    text verbatim (no escaping for now).
    """
    rows_list: List[Row] = list(rows)
    if not rows_list:
        return ""

    header = rows_list[0]
    body = rows_list[1:]

    widths = _compute_column_widths(rows_list)

    header_line = _format_row(header, widths)
    separator_line = "| " + " | ".join("-" * w for w in widths) + " |"
    body_lines = [_format_row(r, widths) for r in body]

    lines = [header_line, separator_line, *body_lines]
    return "\n".join(lines)


def to_markdown_table_no_header(rows: Iterable[Row]) -> str:
    """Render a Markdown table that treats all rows as body (no header).

    This can be useful when the sheet has no obvious header row.
    """
    rows_list: List[Row] = list(rows)
    if not rows_list:
        return ""

    widths = _compute_column_widths(rows_list)
    separator_line = "| " + " | ".join("-" * w for w in widths) + " |"

    body_lines = [_format_row(r, widths) for r in rows_list]
    return "\n".join([separator_line, *body_lines])
