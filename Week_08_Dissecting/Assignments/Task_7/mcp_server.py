from mcp.server import MCPServer

mcp = MCPServer("ai4se-local-server")


@mcp.tool()
def get_repository_name() -> str:
    """Return the name of this repository."""
    return "AI4SE_Labs_2026"


if __name__ == "__main__":
    mcp.run()