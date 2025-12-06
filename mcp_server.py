from __future__ import annotations

from pathlib import Path
from typing import Optional

from mcp.server.fastmcp import FastMCP

from xlsx_to_md.core import xlsx_sheet_to_markdown


mcp = FastMCP("xlsx-to-md-server", "MCP server for converting XLSX spreadsheets to Markdown tables")


@mcp.tool()
def convert_xlsx_to_markdown(path: str, sheet_name: Optional[str] = None) -> str:
    """Convert a worksheet from an .xlsx file into a Markdown table.

    Parameters
    ----------
    path:
        Filesystem path to the .xlsx workbook.
    sheet_name:
        Optional sheet name. If omitted, the workbook's active sheet is used.
    """
    return xlsx_sheet_to_markdown(Path(path), sheet_name=sheet_name)


if __name__ == "__main__":  # pragma: no cover - manual entry point
    # Run the MCP server over stdio so compatible hosts can launch it.
    mcp.run(transport="stdio")
