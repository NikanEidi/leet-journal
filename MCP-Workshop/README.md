# MCP Workshop

Real, from-zero MCP (Model Context Protocol) practice — alternating nights with the LeetCode side of this repo. Not a tutorial copy-paste: every line of code is written by me, after the logic and syntax are explained to me first, in plain words, with no real code shown. Started 2026-12-21.

Why this exists: I already have 4 real MCP servers in production (`nikblog-mcp`, `career-watch-mcp`, `nikblog-image-mcp`, `scamshield-ca`), all built the same way — tools only. This workshop is where I go deeper into the parts of the protocol I haven't touched yet, one small server at a time, so I can speak to all of it confidently in an interview, not just the slice I happened to need before.

## Structure

- **`notes/`** — one note per session: the concept taught (logic + syntax, no real code examples given), what I actually built, and any real bug I hit while writing it myself.
- **`code/`** — the actual server code, written entirely by me. Claude explains, I type.

## How this works

1. A concept is taught from zero — logic first (why this piece of MCP exists, what problem it solves), then syntax (how the SDK actually expects it to be written) — without ever showing me real working code to copy.
2. I write the server myself in `code/`, run it, and work through whatever breaks.
3. Once I can run it and explain it back, it gets marked done in `notes/`, and the next session picks up either the next MCP concept or a LeetCode pattern — alternating nights.

## Sessions so far

### Session 1 — Resources (2026-12-21)

Built `code/resources_server.py`: exposes every note in `leet-journal/notes/` as an individual MCP Resource (`notes://<slug>`), registered in a loop with a closure-safe factory function (hit and fixed the classic Python late-binding bug along the way — solved it by giving each loop iteration its own function call/scope, not a default-argument trick).

Verified with a real client, not just a local test — connected via `claude mcp add` and asked Claude directly to list the server's resources over the real MCP protocol:

| URI | Topic |
|---|---|
| `notes://linked-list` | Linked List |
| `notes://hashmap` | Hashmap |
| `notes://binary-search` | Binary Search |
| `notes://stack` | Stack |
| `notes://greedy-heap` | Greedy + Heap |

All 5 came back correctly, each resolving to its own real file's content — see `notes/01-resources.md` for the full session writeup.

### Session 2 — Resource Templates (2026-12-22)

Built `code/template_server.py`: a true Resource Template (`code://{slug}`) over `leet-journal/code/`, which (unlike the notes folder) keeps growing every time I solve a new problem — the actual case a template is for. One function, registered once, resolves whichever slug a client asks for at request time instead of a fixed list built ahead of time, which also means the late-binding bug from Session 1 can't happen here (there's no loop defining multiple functions).

Found and fixed a real bug myself: my first version matched filenames with `endswith(f"_{slug}.py")`, which is a suffix check, not an exact-name check — `"01_two_sum.py".endswith("_sum.py")` is `True` even though the real slug is `two_sum`, not `sum`. Fixed by splitting the filename on the first `_` with `.stem.partition("_")[2]` and comparing the result to the slug exactly (`==`), not as a suffix.

Verified with a real client the same way as Session 1 — connected via `claude mcp add` and asked Claude directly to `read_resource` on `code://two_sum`:

It correctly resolved to `01_two_sum.py` and returned its real content, confirming the full chain works end to end — see `notes/02-resource-templates.md` for the full session writeup.
