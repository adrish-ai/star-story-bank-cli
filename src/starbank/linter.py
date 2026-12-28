from __future__ import annotations
import re
from .store import Story

METRIC_RE = re.compile(r"(?:\$\d[\d,.]*[kmbKMB]?|\b\d+(?:\.\d+)?%|\b\d+x\b|\b\d+\s?(?:ms|s|hrs?|users?|qps)\b)", re.IGNORECASE)
TRADEOFF_RE = re.compile(r"\b(trade[- ]?off|rejected|instead of|alternative|downside|risk|rollback|failure)\b", re.IGNORECASE)


def lint_story(story: Story) -> list[str]:
    issues: list[str] = []
    words = re.findall(r"[A-Za-z0-9']+", story.body)
    low = story.body.lower()

    if len(words) > 320:
        issues.append(f"Too long for a 2-minute spoken answer ({len(words)} words; aim for 200-290 words).")
    if not METRIC_RE.search(story.body):
        issues.append("Missing quantified impact metric (add %, $, ms, QPS, or hours saved).")
    i_count = len(re.findall(r"\bi\b", low))
    we_count = len(re.findall(r"\bwe\b", low))
    if we_count > 2 and i_count < we_count:
        issues.append(f"Weak individual ownership signal ('we'={we_count} vs 'I'={i_count}); clarify your personal decisions.")
    if not TRADEOFF_RE.search(low):
        issues.append("No explicit trade-off or rejected alternative mentioned (key Staff/Senior hiring bar signal).")
    for sec in ("situation", "task", "action", "result"):
        if sec not in low:
            issues.append(f"Missing explicit '{sec.title()}' section heading.")
    return issues
