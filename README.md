<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-22" src="https://img.shields.io/badge/updated-2026--12--22-257de0?style=flat-square">
<img alt="items tracked: 434" src="https://img.shields.io/badge/items%20tracked-434-00b894?style=flat-square">
<img alt="days running: 12" src="https://img.shields.io/badge/days%20running-12-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-22 · 25 new items · [read the full digest](digests/2026/12/2026-12-22.md)</sub>

> **LLMs, Agents and Coding led today's coverage.**
>
> - Hacker News: Upload your agent logs to accelerate open-source LLM research
> - GitHub Trending: RinDig/icm-architect
> - OpenAI News: GPT-Ada helps physicists make progress on decades-old problems

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Upload your agent logs to accelerate open-source LLM research](https://commontraces.org/) | Hacker News · 750 pts | `LLMs` `Agents` `Open models` |
| 2 | [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) | Hacker News · 322 pts | `LLMs` `Agents` `Coding` |
| 3 | [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | GitHub Trending | `LLMs` `Agents` `Safety` |
| 4 | [scenario-labs/skills](https://github.com/scenario-labs/skills) | GitHub Trending | `LLMs` `Agents` `Coding` |
| 5 | [GPT-Ada helps physicists make progress on decades-old problems](https://openai.com/index/gpt-ada-physics) | OpenAI News | `LLMs` |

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
| LLMs | 59% | +16.6 pts |
| Reasoning | 25% | +13.2 pts |
| Fine-tuning | 20% | +7.1 pts |

</td><td valign="top">

**📉 Cooling**

| Topic | Share | Change |
|---|---:|---:|
| Evals | 24% | -3.9 pts |
| Safety | 12% | -3.3 pts |
| RAG | 4% | -2.4 pts |

</td></tr></table>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 210 items |
|---|---:|
| LLMs | 59% |
| Agents | 41% |
| Open models | 26% |
| Reasoning | 25% |
| Evals | 24% |
| Efficiency | 23% |
| Fine-tuning | 20% |
| Multimodal | 16% |
| Coding | 15% |
| Safety | 12% |
| Robotics | 10% |
| RAG | 4% |

</details>

## Most mentioned this week

**OpenAI** `34` · **Anthropic** `29` · **Google** `21` · **DeepSeek** `10` · **Mistral** `6` · **NVIDIA** `6` · **Microsoft** `5` · **Hugging Face** `3` · **Qwen** `3` · **xAI** `2`

## Archive

**Latest weekly roll-up:** [2026-W51](weekly/2026-W51.md)

- [2026-12-22](digests/2026/12/2026-12-22.md)
- [2026-12-21](digests/2026/12/2026-12-21.md)
- [2026-12-20](digests/2026/12/2026-12-20.md)
- [2026-12-19](digests/2026/12/2026-12-19.md)
- [2026-12-18](digests/2026/12/2026-12-18.md)
- [2026-12-17](digests/2026/12/2026-12-17.md)
- [2026-12-16](digests/2026/12/2026-12-16.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 12 digests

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
