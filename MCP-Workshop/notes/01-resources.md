# Session 1 — Resources (2026-12-21)

**Goal:** expose every note in `leet-journal/notes/*.md` as individually browsable MCP resources (`notes://<slug>`).

**Built:** `code/resources_server.py` — `get_md_files()` globs the notes folder, `filename_to_slug()` turns `01-hashmap.md` into `hashmap`, and a loop registers one resource per file at `notes://<slug>`.

**Bug I hit and fixed myself:** classic Python late-binding — defining a getter function inside the loop meant every one of them pointed at the *last* file, not its own. Fixed by calling a `make_getter(file_path)` factory function inside the loop instead of a plain nested `def`: each call creates its own fresh local scope, so every returned closure keeps its own file, not the loop's shared variable.

**Other real feedback I got, fixed myself:**
- `filename_to_slug`'s param was named `folder_path` but it's a single file — renamed to `file_path`.
- `split("-", 1)[1]` would've thrown `IndexError` on a hyphen-less filename — switched to `.partition("-")` with a conditional return instead.

**Environment gotcha:** `claude mcp add` with a bare `python3` resolved to the system interpreter (no `mcp` package), causing a silent `-32000` reconnect failure. Fixed by re-adding with the venv's full interpreter path.

**Verified with a real client** — connected via `claude mcp add`, asked Claude to list the server's resources over the real MCP protocol:

| URI | Topic |
|---|---|
| `notes://linked-list` | Linked List |
| `notes://hashmap` | Hashmap |
| `notes://binary-search` | Binary Search |
| `notes://stack` | Stack |
| `notes://greedy-heap` | Greedy + Heap |

All 5 came back correctly, each resolving to its own real file's content.

**Status: done.**
