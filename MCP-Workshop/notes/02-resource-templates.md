# Session 2 — Resource Templates (2026-12-22)

**Goal:** a true Resource Template (`code://{slug}`) over `leet-journal/code/` — unlike the notes folder, this one keeps growing every time I solve a new problem, so it's the real case a template is for.

**Built:** `code/template_server.py` — `find_solution(slug)` globs `code/*.py` fresh on every call (not cached, since the folder grows) and matches the right file; `read_solution(slug)` is the registered resource, returns the file's content or raises if nothing matches.

```python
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
```

**Why Session 1's closure bug can't happen here:** one function registered once, not a loop defining N functions — the SDK passes a fresh `slug` per real request, no shared loop variable to leak.

**Bug I found and fixed myself:** first version matched with `endswith(f"_{slug}.py")` — a suffix check, not an exact-name check. `"01_two_sum.py".endswith("_sum.py")` is `True` even though the real slug is `two_sum`, not `sum`. Fixed with `.stem.partition("_")[2] == slug` — exact comparison after splitting off the leading `NN_`.

**Verified with a real client** — connected via `claude mcp add templates-workshop <venv-python> code/template_server.py`, asked Claude to `read_resource` on `code://two_sum`. Correctly resolved to `01_two_sum.py` and returned its real content.

**Status: done.** Next MCP night: Prompts primitive.
