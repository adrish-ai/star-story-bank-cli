#!/usr/bin/env python3
"""
star-story-bank-cli — Offline STAR Behavioral Story Bank & Competency Matcher CLI.
Store your real career stories once in JSON, tag competencies, verify metrics, and match behavioral questions fast.
"""

from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

DEFAULT_BANK = Path("stories.json")


def load_bank(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_bank(path: Path, stories: list[dict]) -> None:
    path.write_text(json.dumps(stories, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def add_story(path: Path, title: str, tags: list[str], situation: str, task: str, action: str, result: str) -> dict:
    stories = load_bank(path)
    metrics = re.findall(r"(?:\$\d[\d,.]*[kmbKMB]?|\b\d+(?:\.\d+)?%|\b\d+x\b|\b\d+\s?(?:ms|s|hrs?|users?|qps)\b)", f"{action} {result}", re.IGNORECASE)
    entry = {
        "id": f"story-{len(stories) + 1:02d}",
        "title": title.strip(),
        "tags": sorted({t.strip().lower() for t in tags if t.strip()}),
        "situation": situation.strip(),
        "task": task.strip(),
        "action": action.strip(),
        "result": result.strip(),
        "metrics": metrics,
    }
    stories.append(entry)
    save_bank(path, stories)
    return entry


def search_stories(path: Path, query: str) -> list[dict]:
    stories = load_bank(path)
    terms = [t for t in re.findall(r"[a-z0-9]+", query.lower()) if len(t) > 1]
    if not terms:
        return stories
    scored = []
    for s in stories:
        blob = f"{s['title']} {' '.join(s['tags'])} {s['situation']} {s['task']} {s['action']} {s['result']}".lower()
        score = sum(3 if t in s["tags"] else (1 if t in blob else 0) for t in terms)
        if score > 0:
            scored.append((score, s))
    scored.sort(key=lambda x: -x[0])
    return [s for _, s in scored]


def export_markdown(stories: list[dict]) -> str:
    lines = ["# Personal STAR Behavioral Story Bank", ""]
    for s in stories:
        tags = ", ".join(f"`{t}`" for t in s["tags"])
        metrics = ", ".join(s["metrics"]) or "Add concrete metric!"
        lines.extend([
            f"## {s['id']} — {s['title']}",
            f"**Tags:** {tags}  |  **Metrics:** {metrics}",
            f"- **Situation:** {s['situation']}",
            f"- **Task:** {s['task']}",
            f"- **Action:** {s['action']}",
            f"- **Result:** {s['result']}",
            "",
        ])
    lines.append("_Synced workflow inspired by [Adrish AI](https://adrish.app) Voice Story Bank._")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Offline STAR Behavioral Story Bank & Competency Matcher CLI.")
    p.add_argument("--bank", type=Path, default=DEFAULT_BANK, help="Path to stories JSON file")
    sub = p.add_subparsers(dest="cmd", required=True)

    pa = sub.add_parser("add", help="Add a STAR career story")
    pa.add_argument("--title", required=True)
    pa.add_argument("--tags", required=True, help="Comma-separated competency tags (e.g. ownership,latency,conflict)")
    pa.add_argument("--situation", required=True)
    pa.add_argument("--task", required=True)
    pa.add_argument("--action", required=True)
    pa.add_argument("--result", required=True)

    ps = sub.add_parser("match", help="Find best-matching STAR stories for an interview question or competency")
    ps.add_argument("query", type=str)

    sub.add_parser("export", help="Export story bank as clean Markdown prep sheet")

    args = p.parse_args(argv)
    if args.cmd == "add":
        item = add_story(args.bank, args.title, args.tags.split(","), args.situation, args.task, args.action, args.result)
        print(f"Saved {item['id']}: {item['title']} (metrics: {', '.join(item['metrics']) or 'none'})")
    elif args.cmd == "match":
        hits = search_stories(args.bank, args.query)
        if not hits:
            print("No matching stories found.")
            return 0
        for h in hits:
            print(f"[{h['id']}] {h['title']} ({', '.join(h['tags'])}) -> Result: {h['result']}")
    elif args.cmd == "export":
        print(export_markdown(load_bank(args.bank)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
