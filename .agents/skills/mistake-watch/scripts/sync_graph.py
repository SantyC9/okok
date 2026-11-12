"""Merge changed mistake notes (16, 18, 19) into the Obsidian Graphify graph.
Run with the graphifyy uv interpreter. Follows UPDATE_GUIDE.md: check_updates.py -> fragment -> apply_update.py.
It only processes the three mistake notes; if anything else changed in the vault it stops and says so.
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(r"C:\Users\User\Documents\Codex\Graphify-Obsidian")
OUT = BASE / "graphify-out"
ROOT = Path(r"C:\Users\User\Downloads\GPT\CHAT GPT")
os.environ["GRAPHIFY_OUT"] = str(OUT)
FAB = ROOT / "Fish a Brainrot"
MISTAKE_NOTES = {str(FAB / n) for n in ("16 - Character Construction Mistakes.md", "18 - Map Building Session and Mistakes (2026-10-10).md", "19 - Session Mistakes Log.md")}
SKIP_REL = {"links_to", "contains", "has_heading", "same_content_sha256", "references_asset"}
LOCK = OUT / ".mistake_sync.lock"
STATUS = OUT / "mistake_sync_status.json"


def status(**k):
    k["time"] = time.strftime("%Y-%m-%d %H:%M:%S")
    STATUS.write_text(json.dumps(k, indent=2), encoding="utf-8")


def run(script, *args):
    return subprocess.run([sys.executable, str(BASE / script), *args], capture_output=True, text=True, cwd=str(BASE), env=os.environ)


def stem(rel):
    return re.sub(r"[^a-z0-9]+", "_", rel.rsplit(".", 1)[0].lower()).strip("_")


def build(G, docs):
    nodes, edges, hyper = [], [], []
    for path in docs:
        rel = Path(path).relative_to(ROOT).as_posix()
        mine = [n for n in G["nodes"] if (n.get("source_file") or "").replace("\\", "/") == rel and n.get("_origin") == "semantic" and n.get("coverage") != "explicit_structure"]
        ids = {n["id"] for n in mine}
        for n in mine:
            nodes.append({"id": n["id"], "label": n.get("label"), "file_type": n.get("file_type") or "concept", "source_file": path,
                          "source_location": n.get("source_location"), "rationale": (n.get("attributes") or {}).get("summary", "")})
        for e in G["links"]:
            if e.get("source") in ids and e.get("_origin") == "semantic" and e.get("relation") not in SKIP_REL:
                edges.append({"source": e["source"], "target": e["target"], "relation": e["relation"], "confidence": e.get("confidence", "EXTRACTED"),
                              "confidence_score": e.get("confidence_score", 1.0), "source_file": path, "source_location": e.get("source_location"), "weight": e.get("weight", 1.0)})
        hyper += [dict(h, source_file=path) for h in G.get("hyperedges", []) if (h.get("source_file") or "").replace("\\", "/") == rel]
        docs_n = [n for n in mine if n.get("file_type") == "document"]
        if docs_n:
            doc_id = docs_n[0]["id"]
        else:
            doc_id = stem(rel) + "_document"
            nodes.append({"id": doc_id, "label": Path(path).stem, "file_type": "document", "source_file": path, "source_location": None,
                          "rationale": "Mistake log note; entries are added automatically by the mistake-watch skill."})
        text = Path(path).read_text(encoding="utf-8-sig")
        for m in re.finditer(r"\*\*A(\d+) \((\d{4}-\d\d-\d\d)\) (.+?)\.\*\* (.+)", text):
            nid = f"{stem(rel)}_auto_mistake_a{m.group(1)}"
            if nid in ids:
                continue
            nodes.append({"id": nid, "label": f"Auto-logged mistake A{m.group(1)}: {m.group(3)[:80]}", "file_type": "rationale", "source_file": path,
                          "source_location": None, "rationale": m.group(4)[:700]})
            edges.append({"source": doc_id, "target": nid, "relation": "references", "confidence": "EXTRACTED", "confidence_score": 1.0,
                          "source_file": path, "source_location": None, "weight": 1.0})
    return {"nodes": nodes, "edges": edges, "hyperedges": hyper, "input_tokens": 0, "output_tokens": 0}


def acquire():
    try:
        os.close(os.open(str(LOCK), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return True
    except FileExistsError:
        if time.time() - LOCK.stat().st_mtime < 1800:
            return False
        os.remove(str(LOCK))
        os.close(os.open(str(LOCK), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return True


def main():
    if not acquire():
        status(state="busy", note="another sync is running; it re-checks for new entries before finishing")
        return
    try:
        merged = []
        for _ in range(3):
            run("check_updates.py")
            req = json.loads((BASE / "incremental_request.json").read_text(encoding="utf-8-sig"))
            ch = req["changed_sources"]
            if not any(ch.values()) and not req["deleted_sources"]:
                status(state="merged_then_clean" if merged else "clean", sources=merged)
                return
            docs = ch.get("document", [])
            other = [p for t, fl in ch.items() if t != "document" for p in fl] + [d for d in docs if d not in MISTAKE_NOTES]
            if other or req["deleted_sources"] or req["privacy_blocked"]:
                status(state="blocked", reason="other vault sources changed or privacy flags; run UPDATE_GUIDE.md manually", other=other[:20])
                return
            G = json.loads((OUT / "graph.json").read_text(encoding="utf-8"))
            frag = build(G, docs)
            G = None
            fp = BASE / "mistake_fragment.json"
            fp.write_text(json.dumps(frag, ensure_ascii=False), encoding="utf-8")
            r = run("apply_update.py", str(fp))
            if r.returncode != 0:
                status(state="failed", stderr=(r.stderr or "")[-1500:])
                return
            merged += docs
            status(state="merged", sources=merged, result=(r.stdout or "").strip()[-300:])
        status(state="merged_more_pending")
    finally:
        if LOCK.exists():
            os.remove(str(LOCK))


main()