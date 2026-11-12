---
name: fish-brainrot-catchup
description: Start-of-chat catch-up for Fish a Brainrot. Reads the Graphify graph and the Obsidian vault, finds what changed since the graph last saw it (especially Graphify), and briefs me on what the project is and where it stands. Use when the user pastes "catch up", "fish-brainrot-catchup", "what changed", "get up to speed", or opens a new chat about Fish a Brainrot / C:\Users\User\Downloads\GPT\CHAT GPT with no specific task yet.
---

# Fish a Brainrot: catch-up

Goal: in one pass, know what the project is, what changed lately in Graphify and the vault, and what the graph is missing. Read-only. Do not start any task afterwards; wait.

## Steps
1. Read `C:\Users\User\Documents\Codex\Graphify-Obsidian\PROJECT_BRIEF.md` (project, loop, rules). the Codex memory/AGENTS.md context is already loaded; open a file only if its name matches a changed area.
2. Run the report (about 5 s, writes nothing):
   `& 'C:\Users\User\AppData\Roaming\uv\tools\graphifyy\Scripts\python.exe' 'C:\Users\User\.claude\skills\fish-brainrot-catchup\scripts\catchup.py'`
   Add `--no-graph` for a fast run without loading `graph.json`. It prints: graph age and last merge, vault files changed since the graph's `sync_state.json`, the newest notes (headings and last lines), graph size and god nodes, and changed files that have no graph nodes.
3. Use the `graphify-obsidian` MCP for context (not vault scans): `query_graph` (depth 2, token_budget 1500) once per changed topic, e.g. the newest revision folder names, then `get_node`. If the MCP is not connected, say so.
4. Read only what the report points at: the newest note's `NOTES.md` "Not done / limits" section, notes 16, 17 and 19 (Session Mistakes Log) tails; notes 13, Status and Handoff were archived on 2026-10-28. Do not re-read old notes.
5. Reply in at most 12 lines:
   - what the project is (2 lines) and the current phase;
   - Graphify: last merge date, nodes/edges, how far the vault is ahead of it, which changed notes/code are NOT in the graph, what the mistake-sync status is;
   - vault: the 3-5 most recent changes in plain words, each with its source note;
   - open items and limits stated in the newest notes;
   - one line: "ready".

## Rules
- Never write to the vault or `.obsidian`. Do not run `check_updates.py` or `apply_update.py` unasked: the first rewrites `incremental_request.json`, the second rewrites the graph. Offer the update (`UPDATE_GUIDE.md`) and wait for a yes.
- Notes are authoritative; the graph is an index. If they disagree or the graph is silent, say so. Cite the note for every fact.
- Binary changes (`.png`, `.blend`, `.fbx`, `.glb`) are counted only. Do not claim you understood images, models or `PROJECT.rbxl`.
- Newest dated "current" note wins over older ones. Metadata and recorded tests are not art approval, Studio verification or live gameplay facts.
- If the report errors, show the error line and fall back to PROJECT_BRIEF plus `query_graph`. Do not scan the vault.

## Roblox Notes (2026-10-28)
The numbered section folders, `VAULT_INDEX.md` and `AGENTS.md` at the vault root are the owner Roblox knowledge base, not Fish a Brainrot project state. Do not summarise it in the catch-up and do not read it unless the task is Roblox work (then grep `VAULT_INDEX.md`). `catchup.py` skips its two asset folders (junctions).
