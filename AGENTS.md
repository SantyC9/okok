# Repository skills in Hoplite

When the user's message starts with `/skill-name`, treat it as an explicit request
to load `.agents/skills/skill-name/SKILL.md`. Use an exact directory name and
allow only lowercase letters, digits, and hyphens in the command name. Read the
skill before answering, then apply it to the rest of the message. Resolve its
relative references from its own directory. Keep the usual permissions and
approval requirements. Mention a missing tool or file if it blocks the workflow.

For a message containing only `/skills`, list available skill names from
`.agents/skills/`. Accept a search term after `/skills` to narrow the list.
These shortcuts are prompts sent in chat.

For LihFolk v2.5.0 skill names and vault paths, read
.agents/skills/ask-lihfolk/references/pack.md when working with the LihFolk pack.
