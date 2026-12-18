<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-18" src="https://img.shields.io/badge/updated-2026--12--18-257de0?style=flat-square">
<img alt="items tracked: 344" src="https://img.shields.io/badge/items%20tracked-344-00b894?style=flat-square">
<img alt="days running: 8" src="https://img.shields.io/badge/days%20running-8-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-18 · 43 new items · [read the full digest](digests/2026/12/2026-12-18.md)</sub>

> **LLMs, Agents and Efficiency led today's coverage.**
>
> - Hacker News: Mistral 5 Nano and Flash
> - arXiv cs.AI: Decision-Process Cards: Rethinking How RL Claims Are Reported
> - arXiv cs.CL: Tool Use and Reasoning are Key to Weight Space Programming with Open-Weight LLMs

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | Hacker News · 1346 pts | `Open models` |
| 2 | [Claude Conjectures](https://www.anthropic.com/conjectures) | Hacker News · 587 pts | `LLMs` |
| 3 | [Decision-Process Cards: Rethinking How RL Claims Are Reported](https://arxiv.org/abs/2612.27947) | arXiv cs.AI | `LLMs` `Agents` `Reasoning` |
| 4 | [In STeP: Speculative Tensor Parallelism for Concurrent Heterogeneous Inference of LLMs](https://arxiv.org/abs/2612.27245) | arXiv cs.AI | `LLMs` `Reasoning` `Open models` |
| 5 | [Tool Use and Reasoning are Key to Weight Space Programming with Open-Weight LLMs](https://arxiv.org/abs/2612.27474) | arXiv cs.CL | `LLMs` `Agents` `Reasoning` |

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
| Reasoning | 22% | +14.5 pts |
| Multimodal | 17% | +9.2 pts |
| Efficiency | 26% | +7.3 pts |

</td><td valign="top">

**📉 Cooling**

| Topic | Share | Change |
|---|---:|---:|
| Evals | 28% | -5.9 pts |
| Safety | 13% | -5.2 pts |
| Open models | 21% | -3.8 pts |

</td></tr></table>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 279 items |
|---|---:|
| LLMs | 52% |
| Agents | 41% |
| Evals | 28% |
| Efficiency | 26% |
| Reasoning | 22% |
| Open models | 21% |
| Fine-tuning | 19% |
| Multimodal | 17% |
| Coding | 14% |
| Safety | 13% |
| Robotics | 10% |
| RAG | 6% |

</details>

## Most mentioned this week

**OpenAI** `34` · **Google** `32` · **Anthropic** `16` · **NVIDIA** `8` · **Hugging Face** `7` · **Qwen** `6` · **DeepSeek** `6` · **Meta** `5` · **Microsoft** `4` · **Mistral** `4`

## Archive

**Latest weekly roll-up:** [2026-W50](weekly/2026-W50.md)

- [2026-12-18](digests/2026/12/2026-12-18.md)
- [2026-12-17](digests/2026/12/2026-12-17.md)
- [2026-12-16](digests/2026/12/2026-12-16.md)
- [2026-12-15](digests/2026/12/2026-12-15.md)
- [2026-12-14](digests/2026/12/2026-12-14.md)
- [2026-12-13](digests/2026/12/2026-12-13.md)
- [2026-12-12](digests/2026/12/2026-12-12.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 8 digests

Weekly roll-ups: [2026-W50](weekly/2026-W50.md)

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
