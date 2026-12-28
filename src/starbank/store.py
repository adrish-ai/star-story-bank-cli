from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path

KV_RE = re.compile(r"^([a-zA-Z0-9_-]+)\s*:\s*(.+?)\s*$")


@dataclass(frozen=True)
class Story:
    path: Path
    title: str
    date: str
    tags: list[str]
    principles: list[str]
    body: str


def parse_story_md(path: Path) -> Story:
    lines = path.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    body_start = 0
    if len(lines) >= 3 and lines[0].strip() == "---":
        for i in range(1, min(len(lines), 40)):
            if lines[i].strip() == "---":
                for row in lines[1:i]:
                    m = KV_RE.match(row.strip())
                    if m:
                        meta[m.group(1).lower()] = m.group(2).strip().strip('"\'')
                body_start = i + 1
                break
    tags = [t.strip().lower() for t in meta.get("tags", "").strip("[]").split(",") if t.strip()]
    principles = [p.strip().lower() for p in meta.get("principles", "").strip("[]").split(",") if p.strip()]
    body = "\n".join(lines[body_start:]).strip()
    return Story(
        path=path,
        title=meta.get("title", path.stem),
        date=meta.get("date", ""),
        tags=tags,
        principles=principles,
        body=body,
    )


def load_stories(directory: Path) -> list[Story]:
    return [parse_story_md(p) for p in sorted(directory.glob("*.md"))]
