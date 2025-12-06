# MCP XLSX-to-MD Server

This project is an MCP (Model Context Protocol) server that converts `.xlsx` spreadsheet files into markdown (`.md`) so models can easily read and reason over tabular data.

Planned capabilities:
- Accept `.xlsx` input via MCP tooling.
- Parse worksheets, rows, and cells into a structured internal representation.
- Emit clean, readable markdown tables with appropriate formatting.
- Provide options for selecting sheets, ranges, and formatting styles.

## Running the server

From a shell in the repository root:

```bash
python -m venv venv
source venv/bin/activate
pip install -e .
python mcp_server.py
```

This starts the MCP server over stdio.

## MCP configuration (stdio)

Configure your MCP-compatible client to launch this server as a Python stdio command, for example:

```json
{
  "mcpServers": {
    "xlsx-to-md-server": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-xlsx-to-md-server"
    }
  }
}
```

- `command` runs the Python interpreter.
- `args` points to the `mcp_server.py` entry point.
- `cwd` should be the absolute path to this repository on your machine.

Once configured, the server will expose a `convert_xlsx_to_markdown` tool that accepts:
- `path` (string): filesystem path to the `.xlsx` workbook.
- `sheet_name` (optional string): sheet to convert; if omitted, the active sheet is used.

This repository is currently in its initial setup phase.
