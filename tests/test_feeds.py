import unittest

from tracker.feeds import parse, select
from tracker.report import spark

RSS = b"""<?xml version="1.0"?>
<rss version="2.0"><channel>
  <item><title>New agentic RAG benchmark from Anthropic</title><link>https://a.example/1</link>
        <description>&lt;p&gt;We evaluate LLM agents.&lt;/p&gt;</description></item>
  <item><title>Gardening tips</title><link>https://a.example/2</link></item>
</channel></rss>"""

ATOM = b"""<?xml version="1.0"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry><title>Fine-tuning with LoRA</title>
    <link rel="alternate" href="https://b.example/1"/><summary>Cheap tuning</summary></entry>
</feed>"""

HN = b"""<?xml version="1.0"?><rss version="2.0"><channel>
  <item><title>Show HN: an MCP agent</title><link>https://c.example/1</link>
  <description>&lt;p&gt;Article URL: x&lt;/p&gt;&lt;p&gt;Points: 342&lt;/p&gt;&lt;p&gt;# Comments: 120&lt;/p&gt;</description></item>
</channel></rss>"""


class FeedTests(unittest.TestCase):
    def test_rss(self):
        items = parse(RSS, "rss")
        self.assertEqual([i.url for i in items], ["https://a.example/1", "https://a.example/2"])
        self.assertEqual(items[0].summary, "We evaluate LLM agents.")
        self.assertIsNone(items[0].points)

    def test_atom(self):
        items = parse(ATOM, "atom")
        self.assertEqual(items[0].title, "Fine-tuning with LoRA")
        self.assertEqual(items[0].url, "https://b.example/1")

    def test_hn_engagement(self):
        item = parse(HN, "Hacker News")[0]
        self.assertEqual((item.points, item.comments), (342, 120))

    def test_select_filters_and_tags(self):
        picked = select(parse(RSS, "rss"), max_items=5, require_topic=True)
        self.assertEqual(len(picked), 1)
        self.assertTrue({"Agents", "RAG", "Evals", "LLMs"} <= set(picked[0].topics))
        self.assertEqual(picked[0].entities, ["Anthropic"])

    def test_unfiltered_keeps_feed_order(self):
        picked = select(parse(RSS, "rss"), max_items=5, require_topic=False)
        self.assertEqual([i.url for i in picked], ["https://a.example/1", "https://a.example/2"])

    def test_rejects_entities(self):
        bomb = b'<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "aaaa">]><rss/>'
        with self.assertRaises(ValueError):
            parse(bomb, "bad")

    def test_spark(self):
        self.assertEqual(spark([0, 0]), "▁▁")
        self.assertEqual(spark([0, 4])[-1], "█")


if __name__ == "__main__":
    unittest.main()
