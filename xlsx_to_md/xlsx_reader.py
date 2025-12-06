from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Optional

from openpyxl import load_workbook


def load_sheet_as_2d_array(
    path: str | Path,
    sheet_name: Optional[str] = None,
) -> List[List[str]]:
    """Load a single sheet from an .xlsx file as a 2D list of strings.

    Empty cells are converted to empty strings. Formulas are evaluated to their
    last calculated values when possible (data_only=True).
    """
    workbook_path = Path(path)
    if not workbook_path.is_file():
        raise FileNotFoundError(f"XLSX file not found: {workbook_path}")

    wb = load_workbook(filename=workbook_path, data_only=True)

    if sheet_name is not None:
        if sheet_name not in wb.sheetnames:
            raise ValueError(
                f"Sheet '{sheet_name}' not found in workbook. "
                f"Available sheets: {', '.join(wb.sheetnames)}"
            )
        ws = wb[sheet_name]
    else:
        ws = wb.active

    rows: List[List[str]] = []
    for row in ws.iter_rows(values_only=True):
        rows.append(["" if cell is None else str(cell) for cell in row])

    return rows


def iter_sheets(path: str | Path) -> Iterable[str]:
    """Return an iterable of sheet names in the workbook."""
    workbook_path = Path(path)
    if not workbook_path.is_file():
        raise FileNotFoundError(f"XLSX file not found: {workbook_path}")

    wb = load_workbook(filename=workbook_path, read_only=True, data_only=True)
    return wb.sheetnames
