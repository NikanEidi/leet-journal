from mcp.server.mcpserver import MCPServer
from collections.abc import Callable
from pathlib import Path

mcp = MCPServer("resources")

# every .md file in a folder
def get_md_files(folder_path: str | Path) -> list[Path]:
    directory = Path(folder_path)
    return [f for f in directory.glob("*.md") if f.is_file()]

# "01-hashmap.md" -> "hashmap"
def filename_to_slug(file_path: str | Path) -> str:
    stem = Path(file_path).stem
    before, sep, after = stem.partition("-")

    return after if sep else before

# each note needs its own getter, not one shared closure over the loop
def make_getter(file_path: str | Path) -> Callable[[], str]:
    path = Path(file_path)

    def getter() -> str:
        return path.read_text(encoding="utf-8")

    return getter


# leet-journal/notes, three folders up from this file
notes_dir = Path(__file__).parent.parent.parent / "notes"
md_files = get_md_files(notes_dir)

# one resource per note
for file_path in md_files:
    slug = filename_to_slug(file_path)
    mcp.resource(f"notes://{slug}")(make_getter(file_path))

if __name__ == "__main__":
    mcp.run()
