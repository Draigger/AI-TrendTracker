import csv
import datetime as dt
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

from tracker import charts, report

TODAY = dt.date(2026, 12, 14)


def synthetic_rows(days: int) -> list[dict]:
    rows = []
    for d in range(days):
        day = (TODAY - dt.timedelta(days=d)).isoformat()
        for k in range(10):
            topics = "Agents;LLMs" if k < 3 + d % 4 else "RAG"
            rows.append({"date": day, "source": f"src{k % 3}", "title": "t", "url": f"{day}-{k}",
                         "topics": topics, "entities": "OpenAI", "score": "1", "points": ""})
    return rows


class ChartTests(unittest.TestCase):
    def test_svgs_are_well_formed_for_any_history(self):
        for days in (0, 1, 30):
            rows = synthetic_rows(days)
            for fn in (charts.trend_svg, charts.heatmap_svg, charts.sources_svg):
                for theme in ("light", "dark"):
                    with self.subTest(days=days, chart=fn.__name__, theme=theme):
                        ET.fromstring(fn(rows, TODAY, theme))
        ET.fromstring(charts.banner_svg())

    def test_short_history_shows_placeholder(self):
        self.assertIn("trend lines appear after 3 days", charts.trend_svg(synthetic_rows(2), TODAY))
        self.assertIn("<path", charts.trend_svg(synthetic_rows(10), TODAY))


class SchemaTests(unittest.TestCase):
    def test_v1_csv_is_migrated(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "items.csv"
            path.write_text("date,source,title,url,topics\n"
                            "2026-12-11,Hacker News (100+ points),t,u,Agents\n", encoding="utf-8")
            with mock.patch.object(report, "DATA_CSV", path):
                report.ensure_schema()
                rows = report.load_rows()
            with path.open(encoding="utf-8") as f:
                self.assertEqual(next(csv.reader(f)), report.FIELDS)
        self.assertEqual(rows[0]["source"], "Hacker News")
        self.assertEqual(rows[0]["entities"], "")


if __name__ == "__main__":
    unittest.main()
