<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-21" src="https://img.shields.io/badge/updated-2026--12--21-257de0?style=flat-square">
<img alt="items tracked: 409" src="https://img.shields.io/badge/items%20tracked-409-00b894?style=flat-square">
<img alt="days running: 11" src="https://img.shields.io/badge/days%20running-11-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-21 · 36 new items · [read the full digest](digests/2026/12/2026-12-21.md)</sub>

> **Agents, LLMs and Open models led today's coverage.**
>
> - Hacker News: Block Anthropic traffic from your websites
> - arXiv cs.AI: Decentralized Agent Swarms: How Do Agents Communicate and Coordinate?
> - arXiv cs.CL: Edit-Induced Dependency Mismatch: Propagation Omissions, Recovery, and Evaluation Blind Spots in Coding Agents

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Block Anthropic traffic from your websites](https://github.com/LEXUGE/robotic) | Hacker News · 1567 pts | `Robotics` |
| 2 | [I got a live feed of everyone's Gemini chat titles](https://paul.koeck.dev/writeups/gemini-chat-titles) | Hacker News · 779 pts | `LLMs` |
| 3 | [Decentralized Agent Swarms: How Do Agents Communicate and Coordinate?](https://arxiv.org/abs/2612.31265) | arXiv cs.AI | `Agents` `Evals` `Open models` |
| 4 | [AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning](https://arxiv.org/abs/2612.31345) | arXiv cs.AI | `Agents` `Multimodal` `Fine-tuning` |
| 5 | [Edit-Induced Dependency Mismatch: Propagation Omissions, Recovery, and Evaluation Blind Spots in Coding Agents](https://arxiv.org/abs/2611.29242) | arXiv cs.CL | `Agents` `Evals` `Reasoning` |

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
| LLMs | 58% | +19.3 pts |
| Reasoning | 28% | +19.2 pts |
| Fine-tuning | 22% | +9.2 pts |

</td><td valign="top">

**📉 Cooling**

| Topic | Share | Change |
|---|---:|---:|
| RAG | 5% | -1.7 pts |
| Safety | 14% | -0.6 pts |

</td></tr></table>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 234 items |
|---|---:|
| LLMs | 58% |
| Agents | 43% |
| Evals | 29% |
| Reasoning | 28% |
| Open models | 26% |
| Efficiency | 25% |
| Fine-tuning | 22% |
| Multimodal | 18% |
| Coding | 17% |
| Safety | 14% |
| Robotics | 11% |
| RAG | 5% |

</details>

## Most mentioned this week

**OpenAI** `31` · **Google** `22` · **Anthropic** `22` · **DeepSeek** `10` · **NVIDIA** `6` · **Mistral** `6` · **Qwen** `5` · **Meta** `3` · **Microsoft** `3` · **Hugging Face** `3` · **xAI** `1`

## Archive

**Latest weekly roll-up:** [2026-W51](weekly/2026-W51.md)

- [2026-12-21](digests/2026/12/2026-12-21.md)
- [2026-12-20](digests/2026/12/2026-12-20.md)
- [2026-12-19](digests/2026/12/2026-12-19.md)
- [2026-12-18](digests/2026/12/2026-12-18.md)
- [2026-12-17](digests/2026/12/2026-12-17.md)
- [2026-12-16](digests/2026/12/2026-12-16.md)
- [2026-12-15](digests/2026/12/2026-12-15.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 11 digests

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
