from __future__ import annotations

import importlib.util
import json
import unittest
from datetime import date
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts/collect_last30.py"
SPEC = importlib.util.spec_from_file_location("collect_last30", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class CollectLast30Tests(unittest.TestCase):
    def test_extract_report_ignores_progress_json(self) -> None:
        report = {
            "topic": "enterprise AI",
            "range": {"days": 30},
            "youtube": [{"title": "Example", "date": "2026-08-20"}],
        }
        text = 'progress {"step": 1}\n' + json.dumps(report) + "\nWEBSEARCH REQUIRED"
        self.assertEqual(MODULE.extract_report(text), report)

    def test_partition_enforces_window_and_preserves_unknowns(self) -> None:
        items = [
            {"title": "recent", "date": "2026-08-20"},
            {"title": "old", "date": "2025-08-20"},
            {"title": "unknown"},
        ]
        recent, old, undated = MODULE.partition_by_window(
            items, date(2026, 8, 1), date(2026, 8, 26)
        )
        self.assertEqual([item["title"] for item in recent], ["recent"])
        self.assertEqual([item["title"] for item in old], ["old"])
        self.assertEqual([item["title"] for item in undated], ["unknown"])

    def test_parse_compact_and_iso_dates(self) -> None:
        self.assertEqual(MODULE.parse_item_date({"upload_date": "20260818"}), date(2026, 8, 18))
        self.assertEqual(
            MODULE.parse_item_date({"published_at": "2026-08-18T12:30:00Z"}),
            date(2026, 8, 18),
        )

    def test_normalize_hn_and_github_items(self) -> None:
        hn = MODULE._normalize_hn_hits(
            {
                "hits": [
                    {
                        "objectID": "12345",
                        "title": "New video agent",
                        "url": "https://example.com/post",
                        "author": "alice",
                        "points": 99,
                        "num_comments": 20,
                        "created_at": "2026-12-20T10:00:00Z",
                    }
                ]
            }
        )
        self.assertEqual(hn[0]["hn_url"], "https://news.ycombinator.com/item?id=12345")
        self.assertEqual(hn[0]["points"], 99)

        gh = MODULE._normalize_github_items(
            {
                "items": [
                    {
                        "full_name": "org/repo",
                        "description": "demo",
                        "html_url": "https://github.com/org/repo",
                        "stargazers_count": 420,
                        "forks_count": 30,
                        "language": "TypeScript",
                        "created_at": "2026-01-01T00:00:00Z",
                        "pushed_at": "2026-12-22T00:00:00Z",
                    }
                ]
            }
        )
        self.assertEqual(gh[0]["title"], "org/repo")
        self.assertEqual(gh[0]["stars"], 420)
        self.assertEqual(MODULE.parse_item_date(gh[0]), date(2026, 12, 22))

    def test_collect_builtin_keyless_partitions_and_degrades_gracefully(self) -> None:
        def fake_fetch(url: str, timeout: int, headers: dict[str, str] | None) -> dict:
            if "hn.algolia.com" in url:
                return {
                    "hits": [
                        {"objectID": "1", "title": "recent-hn", "created_at": "2026-12-24T00:00:00Z"},
                        {"objectID": "2", "title": "old-hn", "created_at": "2025-01-01T00:00:00Z"},
                    ]
                }
            raise TimeoutError("simulated github timeout")

        def fake_ytdlp(query: str, limit: int, timeout: int):
            return (
                [
                    {"title": "recent-yt", "upload_date": "20261225"},
                    {"title": "undated-yt"},
                ],
                None,
            )

        res = MODULE.collect_builtin_keyless(
            topic="AI video",
            video_query="AI video",
            days=14,
            mode="quick",
            timeout=30,
            fetch_json=fake_fetch,
            ytdlp_runner=fake_ytdlp,
            today=date(2026, 12, 26),
        )
        self.assertEqual(res["collector_mode"], "builtin_keyless")
        self.assertEqual(res["source_status"]["hackernews"], "ok")
        self.assertEqual(res["source_status"]["github"], "unavailable")
        self.assertEqual(res["source_status"]["youtube"], "ok")
        self.assertEqual([x["title"] for x in res["recent"]["hackernews"]], ["recent-hn"])
        self.assertEqual([x["title"] for x in res["background"]["hackernews"]], ["old-hn"])
        self.assertEqual([x["title"] for x in res["recent"]["youtube"]], ["recent-yt"])
        self.assertEqual(res["counts"]["github_recent"], 0)
        self.assertEqual(len(res["background"]["undated"]), 1)


if __name__ == "__main__":
    unittest.main()
