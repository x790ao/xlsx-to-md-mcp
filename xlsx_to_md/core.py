from __future__ import annotations

from pathlib import Path
from typing import Optional

from .xlsx_reader import load_sheet_as_2d_array
from .markdown_renderer import to_markdown_table


def xlsx_sheet_to_markdown(
    path: str | Path,
    sheet_name: Optional[str] = None,
) -> str:
    """Convert a single worksheet from an .xlsx file into a Markdown table.

    Parameters
    ----------
    path:
        Path to the .xlsx file.
    sheet_name:
        Optional sheet name. If omitted, the workbook's active sheet is used.
    """
    rows = load_sheet_as_2d_array(path, sheet_name=sheet_name)
    return to_markdown_table(rows)
