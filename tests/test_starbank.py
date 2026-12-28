import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from starbank.linter import lint_story
from starbank.search import bm25_rank
from starbank.store import Story, load_stories


class TestStarbank(unittest.TestCase):
    def test_example_stories_pass_rubric_lint(self):
        stories = load_stories(ROOT / "examples" / "stories")
        self.assertEqual(len(stories), 2)
        for s in stories:
            self.assertEqual(lint_story(s), [], f"Unexpected issues in {s.path.name}")

    def test_bm25_ranks_conflict_story_first(self):
        stories = load_stories(ROOT / "examples" / "stories")
        hits = bm25_rank(stories, "Tell me about a disagreement or scope conflict with product")
        self.assertIn("Conflict", hits[0][1].title)

    def test_linter_flags_weak_we_story_without_metrics(self):
        weak = Story(Path("weak.md"), "Weak", "2026-01-01", [], [], "We did a project and we fixed bugs and we launched it.")
        issues = lint_story(weak)
        self.assertGreaterEqual(len(issues), 4)


if __name__ == "__main__":
    unittest.main()
