from __future__ import annotations
import math
import re
from collections import Counter
from .store import Story

TOKEN_RE = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def bm25_rank(stories: list[Story], query: str, k1: float = 1.5, b: float = 0.75) -> list[tuple[float, Story]]:
    """Rank Markdown career stories using Okapi BM25 over title, tags, leadership principles, and body."""
    q_terms = _tokens(query)
    if not q_terms or not stories:
        return [(0.0, s) for s in stories]

    docs = [_tokens(f"{s.title} {s.title} {' '.join(s.tags * 3)} {' '.join(s.principles * 3)} {s.body}") for s in stories]
    avgdl = sum(len(d) for d in docs) / len(docs)
    n = len(docs)
    df = Counter()
    for d in docs:
        for t in set(d):
            df[t] += 1

    scored: list[tuple[float, Story]] = []
    for story, d in zip(stories, docs):
        tf = Counter(d)
        dl = len(d)
        score = 0.0
        for t in q_terms:
            if tf[t] == 0:
                continue
            idf = math.log((n - df[t] + 0.5) / (df[t] + 0.5) + 1.0)
            score += idf * ((tf[t] * (k1 + 1)) / (tf[t] + k1 * (1 - b + b * (dl / max(avgdl, 1.0)))))
        if score > 0:
            scored.append((round(score, 3), story))
    scored.sort(key=lambda x: -x[0])
    return scored
