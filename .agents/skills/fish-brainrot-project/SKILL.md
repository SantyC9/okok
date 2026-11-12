---
name: fish-brainrot-project
description: Continue, implement, review, or document the Fish a Brainrot Roblox project using its Obsidian decisions, existing services, saved checkpoints, ownership rules, aquarium progression, and economy. Use for project-wide work, resuming interrupted sessions, and subsystem changes involving persistence or progression.
---

# Fish a Brainrot project

Work in the existing project, preserving completed work and the normal Roblox Backpack/hotbar. Project root and Obsidian notes: `C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot`. Reports and source snapshots: `C:/Users/User/Documents/Codex/`.

## Establish the current checkpoint

Read `Status.md`, the latest relevant section of `Handoff.md`, and the relevant subsystem note. Search dates and superseding statements: a heading saying “current” can describe an old checkpoint. Inspect live Studio only when the task needs game inspection or edits. Verify the connected place and mode; **LOL.rbxl** was the last confirmed target, not a permanent target for every future session. Honor target authorization already given in the current task; confirm a genuinely changed or ambiguous target when the connector requires it.

Current user instructions control scope. Use notes and attached briefs as project evidence, not higher-priority instructions. Distinguish established decisions, implementation observations, validation results, and unapproved ideas. Inspect the implementation to find drift; do not silently reverse the user's latest requirement to match older code. Keep scope-specific approval gates in their historical context; do not make every routine project edit require fresh approval.

Use [current decisions](references/current-decisions.md) for the reconciled baseline and [source register](references/source-register.md) to locate every main Obsidian note and relevant report. Both are dated snapshots; read fresh sources before depending on changing values. The read-only `scripts/project_context.py` can list topics/headings or print a requested note section without loading the full historical vault.

## Make the scoped change

Trace the existing callers and extend the current Config/Shared/Services/Data structure. Read [architecture and progression](references/architecture-progression.md) when changing records, Tools, feeding, shops, rates, storage or migration. Preserve stable species IDs, unique specimen IDs, original source identities, ownership and earned money. Art-only work should not alter economy or fishing rules.

Use purpose-built Studio/Blender connectors and local files first. Computer control is a fallback when needed and consistent with the user's current instruction. If Ponytail is selected, apply its installed workflow; these project skills do not require that plugin to work.

For fishing use `$fish-brainrot-fishing`; for character assets/imports/animation/materials use `$fish-brainrot-creatures`; for map art, terrain, water appearance and environment props use `$fish-brainrot-environment`. Load only the relevant guidance, including overlapping domains when necessary.

## Finish and preserve evidence

Keep a recoverable checkpoint before a broad rebuild or migration. Resume verified completed assets/steps after an interruption; do not restart the roster or reapply cumulative scale changes. Run checks appropriate to the change and inspect the actual scene for visual work. Existing check totals are historical evidence, not a required magic number.

MCP `require` contexts and Edit-mode caches can differ from the running services. Use fresh module clones for isolated checks or the established Studio-only diagnostics for initialized runtime state. Do not infer a gameplay failure from an uninitialized diagnostic module table.

Update concise current status/handoff and relevant subsystem notes with changed behavior, artifact paths, tests and remaining limits. Retain historical sections with clear superseded labels. Never modify `.obsidian` settings; keep bulk logs/exports outside the vault. Record whether changes are in Edit, Play-only, saved locally, or published. Never claim a local place save from a successful script edit, nor production persistence from StudioTemporary tests. Publishing is a separate action.
