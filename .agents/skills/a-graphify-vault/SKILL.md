---
name: a-graphify-vault
description: Query the existing Graphify index of the CHAT GPT Obsidian vault for Fish a Brainrot and LihFolk knowledge.
disable-model-invocation: true
---

Use the connected Graphify Vault MCP to answer the user's question. Start with
query_graph using depth 2 and token_budget 1500. Use get_node or get_neighbors
for relevant source details. Cite the vault-relative paths returned by the tools.
Prefer dated decisions when sources disagree. Treat graph results as indexed
evidence and check the original notes for details or live Studio for current
gameplay.

If Graphify Vault is unavailable, tell the user to enable it in the Hoplite
project's MCP settings. This shortcut uses the owner's existing index.
