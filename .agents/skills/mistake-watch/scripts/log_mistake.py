"""Append an auto-detected mistake to the right Obsidian note and queue a graph sync.

usage: log_mistake.py --domain map|character|general --title T --what W --rule R [--wait | --no-sync]
Writes only to notes 16, 18 or 19 in the Fish a Brainrot vault folder; never touches .obsidian.
"""
import argparse
import datetime
import re
import subprocess
from pathlib import Path

FAB = Path(r"C:\Users\User\Downloads\GPT\CHAT GPT\Fish a Brainrot")
NOTES = {
    "map": FAB / "18 - Map Building Session and Mistakes (2026-10-10).md",
    "character": FAB / "16 - Character Construction Mistakes.md",
    "general": FAB / "19 - Session Mistakes Log.md",
}
HEAD = "## Auto-logged mistakes"
GRAPH_PY = r"C:\Users\User\AppData\Roaming\uv\tools\graphifyy\Scripts\python.exe"
SYNC = Path(__file__).with_name("sync_graph.py")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--domain", choices=sorted(NOTES), required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--what", required=True)
    p.add_argument("--rule", required=True)
    p.add_argument("--wait", action="store_true")
    p.add_argument("--no-sync", action="store_true")
    a = p.parse_args()
    note = NOTES[a.domain]
    if not note.exists():
        note.write_text(
            "# 19 - Session Mistakes Log\n\nAutomatic log of mistakes found in Claude Code chats (non-character, non-map work), written by the mistake-watch skill. "
            "Other logs: [[16 - Character Construction Mistakes]] and [[18 - Map Building Session and Mistakes (2026-10-10)]].\n",
            encoding="utf-8", newline="\n")
    text = note.read_text(encoding="utf-8-sig")
    n = max([int(x) for x in re.findall(r"\*\*A(\d+) ", text)], default=0) + 1
    if HEAD not in text:
        text = text.rstrip("\n") + "\n\n" + HEAD + "\n"
    entry = f"- **A{n} ({datetime.date.today().isoformat()}) {a.title.strip().rstrip('.')}.** {a.what.strip()} Rule: {a.rule.strip()}\n"
    note.write_text(text.rstrip("\n") + "\n" + entry, encoding="utf-8", newline="\n")
    print(f"logged A{n} in {note.name}")
    if a.no_sync:
        return
    if a.wait:
        r = subprocess.run([GRAPH_PY, str(SYNC)], capture_output=True, text=True)
        print((r.stdout or "")[-1200:], (r.stderr or "")[-400:])
    else:
        subprocess.Popen([GRAPH_PY, str(SYNC)], creationflags=0x00000008 | 0x00000200,
                         stdout=open(SYNC.with_name("sync.log"), "a"), stderr=subprocess.STDOUT, close_fds=True)
        print("graph sync started in background (status: graphify-out/mistake_sync_status.json)")


main()