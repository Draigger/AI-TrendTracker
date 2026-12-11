import datetime as dt
import os
import unittest
from unittest import mock

from tracker import summarize
from tracker.feeds import Item
from tracker.score import movers, score, top_items

TODAY = dt.date(2026, 12, 14)


def rows_for(day: dt.date, n: int, topics: str) -> list[dict]:
    return [{"date": day.isoformat(), "source": "s", "topics": topics} for _ in range(n)]


class ScoreTests(unittest.TestCase):
    def test_engagement_and_weight_raise_score(self):
        plain = Item("arXiv cs.AI", "t", "u", topics=["Agents"])
        hn = Item("Hacker News", "t", "u", topics=["Agents"], points=500, comments=200)
        self.assertGreater(score(hn), score(plain))

    def test_topic_bonus_is_capped(self):
        a = Item("GitHub Trending", "t", "u", topics=["x"] * 4)
        b = Item("GitHub Trending", "t", "u", topics=["x"] * 12)
        self.assertEqual(score(a), score(b))

    def test_top_items_limits_per_source(self):
        items = [Item("A", str(k), str(k), score=10 - k) for k in range(5)] + [Item("B", "b", "b", score=1)]
        picked = top_items(items, n=3, per_source=2)
        self.assertEqual([i.source for i in picked], ["A", "A", "B"])

    def test_movers_needs_two_windows(self):
        self.assertIsNone(movers(rows_for(TODAY, 30, "Agents"), TODAY))

    def test_movers_uses_share_not_volume(self):
        prev = rows_for(TODAY - dt.timedelta(days=8), 40, "Agents") + rows_for(TODAY - dt.timedelta(days=8), 40, "RAG")
        cur = rows_for(TODAY, 15, "Agents") + rows_for(TODAY, 5, "RAG")
        result = {t: delta for t, _, delta in movers(prev + cur, TODAY)}
        self.assertAlmostEqual(result["Agents"], 25.0)   # 50% -> 75%
        self.assertAlmostEqual(result["RAG"], -25.0)     # 50% -> 25%, despite similar raw counts


class SummaryTests(unittest.TestCase):
    items = [Item("Hacker News", "Big agent launch", "u1", topics=["Agents", "LLMs"], score=5),
             Item("arXiv cs.AI", "RAG paper", "u2", topics=["RAG", "Agents"], score=2)]

    def test_fallback_without_key(self):
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": ""}):
            s = summarize.summarize(self.items)
        self.assertEqual(s.by, "keywords")
        self.assertIn("Agents", s.theme)
        self.assertEqual(s.takeaways[0], "Hacker News: Big agent launch")

    def test_fallback_when_api_errors(self):
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "k"}), \
             mock.patch.object(summarize, "gemini", side_effect=TimeoutError):
            self.assertEqual(summarize.summarize(self.items).by, "keywords")

    def test_gemini_output_is_sanitized(self):
        body = (b'{"candidates":[{"content":{"parts":[{"text":"{\\"theme\\": \\"<b>Agents</b> day\\", '
                b'\\"takeaways\\": [\\"[click](http://x)\\", \\"two\\", \\"three\\", \\"four\\"]}"}]}}]}')
        resp = mock.MagicMock()
        resp.__enter__.return_value.read.return_value = body
        with mock.patch("urllib.request.urlopen", return_value=resp):
            s = summarize.gemini(self.items, "k", "m")
        self.assertEqual(s.by, "gemini")
        self.assertEqual(s.theme, "bAgents/b day")
        self.assertEqual(len(s.takeaways), 3)
        self.assertNotIn("[", s.takeaways[0])


if __name__ == "__main__":
    unittest.main()
