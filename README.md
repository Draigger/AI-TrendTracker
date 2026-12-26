<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-26" src="https://img.shields.io/badge/updated-2026--12--26-257de0?style=flat-square">
<img alt="items tracked: 559" src="https://img.shields.io/badge/items%20tracked-559-00b894?style=flat-square">
<img alt="days running: 16" src="https://img.shields.io/badge/days%20running-16-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-26 · 12 new items · [read the full digest](digests/2026/12/2026-12-26.md)</sub>

> **LLMs, Agents and Open models led today's coverage.**
>
> - Hacker News: Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?
> - GitHub Trending: future-agi/future-agi

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?](https://news.ycombinator.com/item?id=51050528) | Hacker News · 309 pts | `LLMs` |
| 2 | [Inference Cooperative](https://docs.inference.coop/) | Hacker News · 370 pts | `Efficiency` |
| 3 | [future-agi/future-agi](https://github.com/future-agi/future-agi) | GitHub Trending | `LLMs` `Agents` `Evals` |
| 4 | [mlflow/mlflow](https://github.com/mlflow/mlflow) | GitHub Trending | `LLMs` `Agents` `Open models` |

## Trends

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img alt="Topic share over the last 30 days" src="assets/trend.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/heatmap-dark.svg">
  <img alt="Weekly topic heatmap" src="assets/heatmap.svg" width="100%">
</picture>

<table><tr><td valign="top">

**📈 Rising** (7 days vs prior 7)

| Topic | Share | Change |
|---|---:|---:|
| Agents | 49% | +9.7 pts |
| Safety | 19% | +7.1 pts |
| Reasoning | 31% | +7.1 pts |

</td><td valign="top">

**📉 Cooling**

| Topic | Share | Change |
|---|---:|---:|
| RAG | 4% | -3.1 pts |
| Evals | 26% | -2.6 pts |
| Robotics | 8% | -2.2 pts |

</td></tr></table>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 198 items |
|---|---:|
| LLMs | 61% |
| Agents | 49% |
| Reasoning | 31% |
| Evals | 26% |
| Efficiency | 26% |
| Open models | 25% |
| Fine-tuning | 23% |
| Multimodal | 19% |
| Safety | 19% |
| Coding | 14% |
| Robotics | 8% |
| RAG | 4% |

</details>

## Most mentioned this week

**Anthropic** `30` · **OpenAI** `30` · **Google** `16` · **DeepSeek** `11` · **Mistral** `5` · **xAI** `4` · **Microsoft** `4` · **Qwen** `3` · **NVIDIA** `3` · **Meta** `2` · **Hugging Face** `2`

## Archive

**Latest weekly roll-up:** [2026-W51](weekly/2026-W51.md)

- [2026-12-26](digests/2026/12/2026-12-26.md)
- [2026-12-25](digests/2026/12/2026-12-25.md)
- [2026-12-24](digests/2026/12/2026-12-24.md)
- [2026-12-23](digests/2026/12/2026-12-23.md)
- [2026-12-22](digests/2026/12/2026-12-22.md)
- [2026-12-21](digests/2026/12/2026-12-21.md)
- [2026-12-20](digests/2026/12/2026-12-20.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 16 digests

Weekly roll-ups: [2026-W51](weekly/2026-W51.md) · [2026-W50](weekly/2026-W50.md)

</details>

<details>
<summary>Items per source, last 30 days</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sources-dark.svg">
  <img alt="Items per source over the last 30 days" src="assets/sources.svg" width="100%">
</picture>

</details>

<!-- TRACKER:END -->

## About

AI-TrendTracker is a self-running research feed. Every morning a GitHub Action reads public RSS/Atom feeds, ranks what's new, and publishes a briefing, so a picture of where the AI field's attention is going builds up over time.

| | |
|---|---|
| **Sources** | arXiv (cs.AI, cs.CL, cs.LG), Hugging Face Blog, Hacker News (100+ points), GitHub Trending, OpenAI News, Google AI Blog |
| **Per item** | 12 topic tags, lab/model mentions, a relevance score (source weight + topic match + HN engagement) |
| **Outputs** | [daily digests](digests/) · [weekly roll-ups](weekly/) · [`data/items.csv`](data/items.csv) dataset · the charts above |
| **AI summary** | Optional: 3 takeaways from Gemini when a `GEMINI_API_KEY` secret is set, a keyword summary otherwise |
| **Dependencies** | None. Python standard library only, with no scrapers and no required keys. |

## How it works

```mermaid
flowchart LR
    A[RSS / Atom feeds] --> B[parse + dedupe]
    B --> C[tag topics & entities]
    C --> D[score & rank]
    D --> E{GEMINI_API_KEY?}
    E -- yes --> F[Gemini takeaways]
    E -- no --> G[keyword summary]
    F --> H[digest + dataset]
    G --> H
    H --> I[SVG charts]
    I --> J[README]
```

| Module | Job |
|---|---|
| [`tracker/config.py`](tracker/config.py) | Sources, topic and entity regexes, weights. **The only file you need to edit.** |
| [`tracker/feeds.py`](tracker/feeds.py) | Fetch and parse RSS/Atom, tag topics and entities |
| [`tracker/score.py`](tracker/score.py) | Cross-source ranking, rising/cooling topic math |
| [`tracker/summarize.py`](tracker/summarize.py) | Gemini summary with a keyword fallback that always works |
| [`tracker/charts.py`](tracker/charts.py) | Light/dark SVG charts, colour-blind-safe palette |
| [`tracker/report.py`](tracker/report.py) | Digests, weekly roll-ups, dataset, this README |

**Built to run unattended:** a broken feed is skipped and noted, a failed AI call falls back to keywords, it runs at most once per day, and it never makes empty commits.

## Run locally

```bash
python -m unittest discover -s tests   # tests
python -m tracker                      # today's digest, charts and README
GEMINI_API_KEY=... python -m tracker   # with AI takeaways (optional)
```

Requires Python 3.10+.

## Roadmap

- [x] Cross-source ranking and daily Top 5
- [x] Light/dark SVG trend charts and weekly heatmap
- [x] Optional Gemini summary
- [x] Weekly roll-ups
- [ ] GitHub Pages dashboard with search
- [ ] Per-topic RSS feed of this digest
