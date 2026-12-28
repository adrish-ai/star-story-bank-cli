import tempfile
import unittest
from pathlib import Path
from star_bank import add_story, search_stories, export_markdown, load_bank


class TestStarBank(unittest.TestCase):
    def test_add_match_and_export(self):
        with tempfile.TemporaryDirectory() as td:
            bank = Path(td) / "stories.json"
            add_story(
                bank,
                title="Zero-downtime Postgres migration",
                tags=["ownership", "migration", "scale"],
                situation="Legacy DB hit 90% CPU during peak traffic.",
                task="Migrate 120M rows with zero customer downtime.",
                action="Built dual-write pipeline with idempotent backfill and shadow read checks.",
                result="Cut p99 latency by 58% and saved $14k/month.",
            )
            add_story(
                bank,
                title="Resolving PM vs Eng scope conflict",
                tags=["conflict", "leadership"],
                situation="Launch deadline clashed with missing telemetry.",
                task="Align stakeholders without slipping launch.",
                action="Proposed phased rollout with 2-day kill-switch telemetry first.",
                result="Shipped on time with 0 SEV-1 incidents and 22% higher activation.",
            )
            hits = search_stories(bank, "Tell me about a conflict with a PM")
            self.assertEqual(hits[0]["title"], "Resolving PM vs Eng scope conflict")
            md = export_markdown(load_bank(bank))
            self.assertIn("Zero-downtime Postgres migration", md)
            self.assertIn("58%", md)


if __name__ == "__main__":
    unittest.main()
