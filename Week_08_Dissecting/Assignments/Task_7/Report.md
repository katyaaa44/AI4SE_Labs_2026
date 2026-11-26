# Task 7 Report

I created a local MCP server with one tool
`get_repository_name`.

The implementation is in `mcp_server.py` and
configation is in `.mcp.json`.

I asked Copilot to use the tool and it successfully
returned the repository name `AI4SE_Labs_2026`.

## Configuration

I used a relative path in `.mcp.json` instead of absolute path. By default it uses `.venv/bin/python`. For a different Python location or Windows, the `MCP_PYTHON` environment variable can be set. Before running the server, it is necessary to create a virtual environment and install `mcp==2.3.0`.