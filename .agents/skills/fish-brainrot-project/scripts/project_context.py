"""Read-only, topic-scoped lookup of the Fish a Brainrot Obsidian notes."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_ROOT = Path("C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot")
TOPICS = {
    "project": ["00 - START HERE.md", "01 - Master Design.md", "02 - Development Status.md", "03 - Codex Handoff.md", "Status.md", "Handoff.md", "11 - Decisions.md", "12 - Future Ideas.md"],
    "architecture": ["04 - Architecture.md", "11 - Decisions.md"],
    "fishing": ["05 - Fishing System.md", "07 - Brainrots and Rarities.md", "08 - Economy.md", "09 - Bugs.md", "10 - Testing.md"],
    "progression": ["06 - Aquarium and Progression.md", "08 - Economy.md", "04 - Architecture.md", "09 - Bugs.md", "10 - Testing.md"],
    "creatures": ["07 - Brainrots and Rarities.md", "13 - Work Log and Art Direction.md", "14 - Model Production and Source Labels.md", "10 - Testing.md"],
    "environment": ["Status.md", "Handoff.md", "13 - Work Log and Art Direction.md", "06 - Aquarium and Progression.md", "09 - Bugs.md", "10 - Testing.md"],
}


def section(text, query):
    headings = list(re.finditer(r"^(#{1,6}) (.+)$", text, re.MULTILINE))
    matches = [i for i, h in enumerate(headings) if query.casefold() in h[2].casefold()]
    if len(matches) != 1:
        titles = [headings[i][2] for i in matches]
        raise ValueError(f"Section must match exactly one heading; got {titles}")
    index = matches[0]
    head = headings[index]
    end = next((h.start() for h in headings[index + 1:] if len(h[1]) <= len(head[1])), len(text))
    return text[head.start():end].strip()


def note_path(root, name):
    if not name.endswith(".md"):
        name += ".md"
    path = (root / name).resolve()
    if path.parent != root.resolve():
        raise ValueError("Read a main note by its filename, not a path outside the project root")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--topic", choices=[*TOPICS, "all"], default="project")
    parser.add_argument("--read", action="append", default=[], metavar="NOTE")
    parser.add_argument("--section", help="Unique heading substring for a requested note")
    parser.add_argument("--max-chars", type=int, default=24000)
    args = parser.parse_args()
    if args.max_chars <= 0 or (args.section and len(args.read) != 1):
        parser.error("Use a positive --max-chars; --section requires exactly one --read note")
    if args.read:
        remaining = args.max_chars
        for name in args.read:
            path = note_path(args.root, name)
            text = path.read_text(encoding="utf-8-sig")
            if args.section:
                text = section(text, args.section)
            print(f"\nSOURCE: {path.as_posix()}\n")
            print(text[:remaining])
            if len(text) > remaining:
                print(f"[TRUNCATED: printed {remaining} of {len(text)} characters; narrow --section or increase --max-chars]")
            remaining = max(0, remaining - len(text))
        return
    names = sorted(set(sum(TOPICS.values(), []))) if args.topic == "all" else TOPICS[args.topic]
    rows = []
    for name in names:
        path = note_path(args.root, name)
        row = {"note": name, "path": path.as_posix(), "exists": path.is_file()}
        if path.is_file():
            raw = path.read_bytes()
            text = raw.decode("utf-8-sig")
            row.update(sha256=hashlib.sha256(raw).hexdigest(), modified_utc=datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(), headings=re.findall(r"^#{1,3} (.+)$", text, re.MULTILINE))
        rows.append(row)
    print(json.dumps({"warning": "Historical notes can conflict. Check supersessions and current user scope; no live game state is established by this lookup.", "topic": args.topic, "notes": rows}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
