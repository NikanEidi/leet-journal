from mcp.server.mcpserver import MCPServer
from pathlib import Path

mcp = MCPServer("templates")


code_dir = Path(__file__).parent.parent.parent / "code"

def find_solution(slug: str) -> Path | None:
    for f in code_dir.glob("*.py"):
        if not f.is_file():
            continue
        file_slug = f.stem.partition("_")[2]  
        if file_slug == slug:
            return f
    return None

@mcp.resource("code://{slug}")
def read_solution(slug: str) -> str:
    path = find_solution(slug)
    if path is None:
        raise ValueError(f"No solution found for slug: {slug}")
    return path.read_text(encoding="utf-8")

if __name__ == "__main__":
    mcp.run()