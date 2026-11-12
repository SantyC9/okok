---
name: mistake-watch
description: ALWAYS ON. Identify mistakes in the chat automatically, without being asked, and log them to Obsidian and Graphify so they are never repeated. Use whenever the user corrects, rejects, reverts or complains about my work ("not what I meant", "wrong", "too small", "revert", "you forgot", "again", "gaps", "overlap"), whenever a check, test or tool call fails because of something I did, whenever I notice my own error (wrong assumption, claimed something I did not verify, broke an old test, uploaded or changed something without asking, wasted tokens), and at the end of any long task. Applies to every project; Fish a Brainrot map work logs to note 18, character work to note 16, everything else to note 19.
---

# Mistake watch

Goal: the user never has to ask "log that mistake". I find mistakes myself, log them immediately, and the graph is updated automatically.

## When a mistake exists (any one is enough)
1. The user's message corrects, rejects, reverts, or repeats an earlier request, or says something is wrong, too small/big/many/few, overlapping, missing, ugly or not what they meant. (A UserPromptSubmit hook adds a `[mistake-watch]` reminder when the wording looks like this; act on the content, not only on the hook.)
2. My own check shows I broke something: a test I changed or broke, a scan that finds holes, a tool error caused by my assumption, a result I reported that later turned out false.
3. I did something without permission (upload, publish, change outside the asked scope) or claimed verification I did not run.
4. I wasted effort in a way that has a reusable lesson (huge re-sent files, wrong tool path, repeated rejected approach).

## What to do (in this order, no asking)
1. Name the mistake in one line: what went wrong and the likely cause.
2. Log it with the script (pick the domain):
   `python C:\Users\User\.claude\skills\mistake-watch\scripts\log_mistake.py --domain map|character|general --title "<short title>" --what "<what happened and why>" --rule "<the rule that prevents it>"`
   - `map` = Fish a Brainrot map, terrain, hills, trees, shops, signs, plots, Studio/Blender map work -> note 18
   - `character` = Fish a Brainrot character models -> note 16
   - `general` = anything else -> note 19 (`19 - Session Mistakes Log.md`, created on first use)
   The script appends `- **A<n> (date) title.** what Rule: rule` under `## Auto-logged mistakes`, then starts a background graph sync (`sync_graph.py`: check_updates -> fragment -> apply_update, status in `Graphify-Obsidian/graphify-out/mistake_sync_status.json`). Use `--wait` to run the sync in the foreground and print the result, `--no-sync` to skip it.
3. Fix the mistake, unless the user asked only to record it. If a correction touches an existing skill (for example `fish-brainrot-map-style` section 9 or `fish-brainrot-dragon-character`), add the rule there too.
4. Tell the user in one short line that it was logged (entry id and note) and whether the graph sync was started. Never say it is logged unless the script printed `logged A<n>`. If the sync status later says `blocked` or `failed`, report it.

## Rules
- Log each distinct mistake once; do not log a new request as a mistake.
- Keep entries factual: what, cause, rule. No blame, no secrets.
- Only notes 16, 18 and 19 are written by the script. Never touch `.obsidian`.
- The graph sync only merges those three notes. If other vault notes changed, it stops with state `blocked`; then follow `Graphify-Obsidian/UPDATE_GUIDE.md` manually.
- At the end of a long task, scan the conversation once for mistakes not yet logged and log them.