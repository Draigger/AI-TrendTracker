# AI-TrendTracker

A daily, automated digest of what the AI field is publishing and discussing, plus a growing dataset of topic trends.

Every morning a GitHub Action reads public RSS/Atom feeds (arXiv cs.AI / cs.CL / cs.LG, Hugging Face Blog, Hacker News, GitHub Trending, OpenAI and Google AI blogs). It then:

1. Tags each item with topics (Agents, RAG, Evals, Reasoning, Fine-tuning, and more)
2. Writes a readable briefing to [`digests/`](digests/)
3. Appends every item to [`data/items.csv`](data/items.csv), a dataset that grows each day
4. Refreshes the trend table below

There are no API keys or third-party dependencies, only the Python standard library.

<!-- TRACKER:START -->

_Last updated: 2026-12-11 · 65 items tracked across 1 daily digest._

### Latest: [2026-12-11](digests/2026-12-11.md)

### Topic trends (mentions per week)

| Topic | Dec 07 | Trend |
|---|---:|---|
| LLMs | 29 | █ |
| Agents | 26 | █ |
| Evals | 22 | █ |
| Open models | 16 | █ |
| Safety | 12 | █ |
| Efficiency | 12 | █ |
| Fine-tuning | 10 | █ |
| Coding | 7 | █ |
| RAG | 6 | █ |
| Reasoning | 5 | █ |
| Multimodal | 5 | █ |
| Robotics | 4 | █ |

### Recent digests

- [2026-12-11](digests/2026-12-11.md)

<!-- TRACKER:END -->

## How it works

```
feeds (RSS/Atom) ──> tracker/feeds.py ──> topic tagging + dedupe ──> tracker/report.py
                                                                     ├─ digests/YYYY-MM-DD.md
                                                                     ├─ data/items.csv
                                                                     └─ README.md (this section)
```

- **Sources and topics** are in [`tracker/config.py`](tracker/config.py). Add a feed or a topic regex there.
- **Resilient:** if one feed fails, the others still publish, and the failed feed is noted at the bottom of the digest.
- **No empty commits:** the workflow commits only when something new arrived.

## Run locally

```bash
python -m unittest discover -s tests   # tests
python -m tracker                      # fetch feeds, write today's digest, update README
```

Requires Python 3.10+.

## Roadmap

- [ ] Optional LLM summary of each day's top items
- [ ] Weekly roll-up post with the biggest movers
- [ ] SVG trend chart
