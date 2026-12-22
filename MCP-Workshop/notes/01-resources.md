# Session 1 — MCP Resources (started 2026-12-21)

## What Resources actually are

Tools are actions — the agent calls them with arguments and the result can differ every time. Resources point to a specific piece of content, addressed by a URI, that the client can list (`list_resources`) and then read (`read_resource`).

A Resource Template (`notes://{pattern}`) is for an open-ended/unknown parameter space the server resolves on demand. That's not what this session builds — we have a known, finite set of note files, so the right approach is registering one static resource per file in a loop, not a true template.

## Tonight's goal

List `leet-journal/notes/*.md` as individually browsable MCP resources (`notes://<slug>` per file). Reading full content and connecting a real client comes in a later session.

## What's built so far (`code/resources_server.py`)

- `get_md_files(folder_path)` — lists every `.md` file in a folder via `pathlib.Path.glob`.
- `filename_to_slug(file_path)` — turns `01-hashmap.md` into `hashmap` via `.stem` + `split("-", 1)[1]`.

Real feedback given on the second function, to fix next session or now if there's energy for it:
- Parameter is named `folder_path` but it's actually a single file — misleading, should be `file_path`.
- Missing a `-> str` return type hint (inconsistent with `get_md_files`).
- Edge case: a filename with no hyphen (e.g. `readme.md`) would throw `IndexError` on `split("-", 1)[1]`. Not a problem for the current `NN-name.md` files, but worth being able to explain in an interview.

## Finished the same night

1. Looped over `get_md_files(...)`, registering one resource per file at `notes://<slug>` via `mcp.resource(f"notes://{slug}")(make_getter(file_path))`.
2. Hit the closure/late-binding bug on purpose and fixed it correctly — not with the default-argument trick, but by calling `make_getter(file_path)` *inside* the loop: each call creates its own fresh local scope (`path`), so every returned `getter` closes over its own file, not the loop's shared variable. Confirmed by reading every registered resource's content directly in a quick script — each one returned a different file's real text, not all five returning the last file.
3. Ran into a real, honest gotcha when connecting a client: `claude mcp add` had registered the server with a bare `python3` command, which resolved to the system Python (no `mcp` installed) instead of the project's `venv/bin/python3` — caused a silent `-32000` reconnect failure with no useful error message. Fixed by removing and re-adding the server with the venv's full interpreter path.
4. Verified end-to-end with a real client (Claude Code via `claude mcp add`, same pattern as `nikblog-mcp`): asked Claude directly to list the server's resources over the real MCP protocol and got back all 5, correctly matched to their notes:

| URI | Topic |
|---|---|
| `notes://linked-list` | Linked List |
| `notes://hashmap` | Hashmap |
| `notes://binary-search` | Binary Search |
| `notes://stack` | Stack |
| `notes://greedy-heap` | Greedy + Heap |

**Status: done.** Next MCP night: a true Resource Template (open-ended parameter, not a known finite set like tonight), or move on to the Prompts primitive.
