from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from . import __version__
from .linter import lint_story
from .search import bm25_rank
from .store import load_stories


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(prog="starbank", description="Local-first Markdown brag-doc & STAR story bank with BM25 search and rubric linter.")
    p.add_argument("--dir", type=Path, default=Path("examples/stories"), help="Directory of Markdown story files")
    p.add_argument("--version", action="version", version=f"starbank {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    ps = sub.add_parser("search", help="Rank stories by competency/prompt using BM25")
    ps.add_argument("query", type=str)
    ps.add_argument("--tsv", action="store_true", help="fzf-friendly tab-separated stdout")

    sub.add_parser("lint", help="Lint all stories for metrics, I-vs-we ownership, length, and trade-offs")
    sub.add_parser("promo-export", help="Export stories as a clean Markdown promo-packet / brag doc")

    args = p.parse_args(argv)
    stories = load_stories(args.dir)
    if args.cmd == "search":
        hits = bm25_rank(stories, args.query)
        for score, s in hits:
            if args.tsv:
                print(f"{score:.2f}\t{s.path.name}\t{s.title}\t{','.join(s.tags)}")
            else:
                print(f"[{score:.2f}] {s.title} ({', '.join(s.tags)}) — {s.path.name}")
        return 0
    if args.cmd == "lint":
        total_issues = 0
        for s in stories:
            issues = lint_story(s)
            total_issues += len(issues)
            status = "PASS" if not issues else f"{len(issues)} ISSUE(S)"
            print(f"{s.path.name}: {status}")
            for i in issues:
                print(f"  - {i}")
        return 1 if total_issues else 0
    if args.cmd == "promo-export":
        print("# Engineering Impact & Promo Packet\n")
        for s in stories:
            print(f"## {s.title} ({s.date})\n**Competencies:** {', '.join(s.tags)}\n\n{s.body}\n")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
