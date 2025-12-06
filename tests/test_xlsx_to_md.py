from __future__ import annotations

from pathlib import Path
import sys

import pytest
from openpyxl import Workbook

# Ensure the project root (containing xlsx_to_md) is importable when running tests directly
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from xlsx_to_md.core import xlsx_sheet_to_markdown
from xlsx_to_md.markdown_renderer import to_markdown_table, to_markdown_table_no_header
from xlsx_to_md.xlsx_reader import iter_sheets, load_sheet_as_2d_array


def create_sample_workbook(tmp_path: Path) -> Path:
    path = tmp_path / "sample.xlsx"
    wb = Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    ws.append(["Name", "Age"])
    ws.append(["Alice", 30])
    ws.append(["Bob", 28])

    ws2 = wb.create_sheet("EmptySheet")
    ws2.append(["Only", "Header"])

    wb.save(path)
    return path


def test_load_sheet_as_2d_array_reads_values(tmp_path: Path) -> None:
    xlsx_path = create_sample_workbook(tmp_path)

    rows = load_sheet_as_2d_array(xlsx_path, sheet_name="Sheet1")

    assert rows == [
        ["Name", "Age"],
        ["Alice", "30"],
        ["Bob", "28"],
    ]


def test_iter_sheets_lists_all_sheets(tmp_path: Path) -> None:
    xlsx_path = create_sample_workbook(tmp_path)

    sheets = list(iter_sheets(xlsx_path))

    assert "Sheet1" in sheets
    assert "EmptySheet" in sheets


def test_to_markdown_table_renders_expected_table() -> None:
    rows = [
        ["Name", "Age"],
        ["Alice", "30"],
        ["Bob", "28"],
    ]

    md = to_markdown_table(rows)

    expected = (
        "| Name  | Age |\n"
        "| ----- | --- |\n"
        "| Alice | 30  |\n"
        "| Bob   | 28  |"
    )
    assert md == expected


def test_to_markdown_table_no_header_renders_without_header_semantics() -> None:
    rows = [
        ["Name", "Age"],
        ["Alice", "30"],
    ]

    md = to_markdown_table_no_header(rows)

    # We do not assert exact formatting here, only that the content appears
    assert "Name" in md
    assert "Age" in md
    assert "Alice" in md
    assert "Alice" in md


def test_xlsx_sheet_to_markdown_integration(tmp_path: Path) -> None:
    xlsx_path = create_sample_workbook(tmp_path)

    md = xlsx_sheet_to_markdown(xlsx_path, sheet_name="Sheet1")

    # Sanity checks
    assert "| Name" in md
    assert "Alice" in md
    assert "Bob" in md


def test_load_sheet_raises_for_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "does_not_exist.xlsx"
    with pytest.raises(FileNotFoundError):
        load_sheet_as_2d_array(missing)


def test_load_sheet_raises_for_missing_sheet(tmp_path: Path) -> None:
    xlsx_path = create_sample_workbook(tmp_path)

    with pytest.raises(ValueError):
        load_sheet_as_2d_array(xlsx_path, sheet_name="Nope")
