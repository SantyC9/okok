"""Read-only catch-up report: what changed in the vault and Graphify since the graph last saw it.
Writes nothing. Usage: python catchup.py [--no-graph] [--days N]"""
import json, os, re, sys, time
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
G = Path(r"C:\Users\User\Documents\Codex\Graphify-Obsidian"); OUT = G / "graphify-out"
ROOT = Path(r"C:\Users\User\Downloads\GPT\CHAT GPT")
SKIP = {".obsidian", ".git", ".claude", "__pycache__", "node_modules", "20 CC0 Library", "30 Models and Environment Kits"}  # the two Roblox asset folders (junctions, 44 GB) are never scanned
fmt = lambda t: time.strftime("%Y-%m-%d %H:%M", time.localtime(t))
rj = lambda p: json.loads(Path(p).read_text(encoding="utf-8-sig"))
norm = lambda s: s.replace("\\", "/").removeprefix(ROOT.as_posix() + "/")

print("== GRAPH FILES ==")
gj = OUT / "graph.json"
print(f"graph.json saved {fmt(gj.stat().st_mtime)} ({gj.stat().st_size/1e6:.0f} MB); now {fmt(time.time())}")
lu = G / "last_update.json"
if lu.exists():
    d = rj(lu); print(f"last merge {fmt(lu.stat().st_mtime)}: {d.get('nodes')} nodes, {d.get('edges')} edges, "
        f"{len(d.get('deleted_sources', []))} deleted, {len(d.get('structure_issues', []))} unresolved links")
    for s in d.get("processed_sources", []): print("  merged:", norm(s))
gs = G / "graph_summary.json"
if gs.exists(): print("initial-build summary:", {k: v for k, v in rj(gs).items() if k in ("communities", "semantic_sources", "semantic_review_partial_sources", "unresolved_edges_not_imported")})
ms = OUT / "mistake_sync_status.json"
if ms.exists(): d = rj(ms); print(f"mistake sync: {d.get('state')} at {d.get('time')}" + (f" ({len(d.get('other', []))} other changed files block it)" if d.get("other") else ""))

print("\n== VAULT CHANGED SINCE THE GRAPH LAST SAW IT ==")
st = G / "sync_state.json"
old = {r["path"].replace("\\", "/"): r for r in rj(st if st.exists() else G / "vault_inventory_before.json")}
cur = {}
for folder, dirs, files in os.walk(ROOT, followlinks=False):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for n in files:
        p = Path(folder) / n; s = p.stat(); cur[p.relative_to(ROOT).as_posix()] = (s.st_size, s.st_mtime_ns, s.st_mtime)
chg = {r: v for r, v in cur.items() if r not in old or (v[0], v[1]) != (old[r]["bytes"], old[r]["mtime_ns"])}
gone = [r for r in old if r not in cur and not SKIP.intersection(Path(r).parts)]
print(f"{len(chg)} new/changed, {len(gone)} deleted, {len(cur)} files in vault")
print("by type:", dict(Counter(Path(r).suffix.lower() or "(none)" for r in chg).most_common(8)))
print("by folder:", dict(Counter("/".join(Path(r).parts[:3]) for r in chg).most_common(8)))
text = [r for r in chg if Path(r).suffix.lower() in (".md", ".luau", ".lua", ".py", ".txt")]
text.sort(key=lambda r: -chg[r][2])
print("newest text/code files:")
ingraph = Counter()
if "--no-graph" not in sys.argv:
    g = json.loads(gj.read_text(encoding="utf-8"))
    ingraph = Counter(norm(n.get("source_file", "")) for n in g["nodes"])
for r in text[:30]:
    print(f"  {fmt(chg[r][2])}  {r}  [graph nodes: {ingraph[r] if ingraph else '?'}]")
if gone: print("deleted (first 10):", gone[:10])

print("\n== NEWEST NOTES (headings + last lines) ==")
for r in [r for r in text if r.endswith(".md")][:6]:
    L = [l.rstrip() for l in (ROOT / r).read_text(encoding="utf-8-sig", errors="replace").splitlines() if l.strip()]
    print(f"- {r} ({len(L)} lines)")
    print("  headings:", " | ".join(l.lstrip('# ')[:60] for l in L if l.startswith("#"))[-400:])
    for l in L[-4:]: print("   >", l[:170])

if ingraph:
    print("\n== WHAT THE GRAPH KNOWS ==")
    deg = Counter()
    for e in g["links"]: deg[e["source"]] += 1; deg[e["target"]] += 1
    lab = {n["id"]: n.get("label") for n in g["nodes"]}
    print(f"{len(g['nodes'])} nodes, {len(g['links'])} edges, {len(g.get('hyperedges', []))} hyperedges, {len({n.get('community') for n in g['nodes']})} communities")
    print("god nodes:", "; ".join(f"{lab.get(i)} ({c})" for i, c in [x for x in deg.most_common(40) if not str(lab.get(x[0])).endswith(".json")][:12]))
    miss = [r for r in text if not ingraph[r]]
    print(f"changed text/code files with NO graph nodes: {len(miss)}")
print("\nNext: query graphify-obsidian for each changed topic, read cited sections only. Graph update = UPDATE_GUIDE.md (ask first).")
