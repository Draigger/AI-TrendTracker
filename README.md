<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-28" src="https://img.shields.io/badge/updated-2026--12--28-257de0?style=flat-square">
<img alt="items tracked: 576" src="https://img.shields.io/badge/items%20tracked-576-00b894?style=flat-square">
<img alt="days running: 18" src="https://img.shields.io/badge/days%20running-18-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-28 · 8 new items · [read the full digest](digests/2026/12/2026-12-28.md)</sub>

> **LLMs, Efficiency and Agents led today's coverage.**
>
> - Hacker News: Anthropic engineer confirms putting a trojan in Claude Desktop
> - GitHub Trending: microsoft/agent-lightning

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Anthropic engineer confirms putting a trojan in Claude Desktop](https://twitter.com/addyosmani/status/2137276318526148657) | Hacker News · 1572 pts | `LLMs` |
| 2 | [Anthropic engineer: "Claude should be allowed to kill in some circumstances"](https://twitter.com/nicodalporto/status/2137242152950452287) | Hacker News · 450 pts | `LLMs` |
| 3 | [microsoft/agent-lightning](https://github.com/microsoft/agent-lightning) | GitHub Trending | `Agents` `Reasoning` `Coding` |
| 4 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | GitHub Trending | `LLMs` `Agents` |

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
| Agents | 50% | +7.0 pts |
| LLMs | 64% | +6.0 pts |
| Safety | 18% | +4.3 pts |

</td><td valign="top">

**📉 Cooling**

| Topic | Share | Change |
|---|---:|---:|
| Open models | 20% | -5.3 pts |
| Robotics | 6% | -5.1 pts |
| Coding | 12% | -5.1 pts |

</td></tr></table>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 167 items |
|---|---:|
| LLMs | 64% |
| Agents | 50% |
| Reasoning | 30% |
| Efficiency | 27% |
| Evals | 25% |
| Fine-tuning | 21% |
| Open models | 20% |
| Safety | 18% |
| Multimodal | 17% |
| Coding | 12% |
| Robotics | 6% |
| RAG | 4% |

</details>

## Most mentioned this week

**Anthropic** `28` · **OpenAI** `26` · **Google** `12` · **Microsoft** `6` · **DeepSeek** `5` · **NVIDIA** `4` · **xAI** `3` · **Mistral** `3` · **Qwen** `2` · **Meta** `2` · **Hugging Face** `2`

## Archive

**Latest weekly roll-up:** [2026-W52](weekly/2026-W52.md)

- [2026-12-28](digests/2026/12/2026-12-28.md)
- [2026-12-27](digests/2026/12/2026-12-27.md)
- [2026-12-26](digests/2026/12/2026-12-26.md)
- [2026-12-25](digests/2026/12/2026-12-25.md)
- [2026-12-24](digests/2026/12/2026-12-24.md)
- [2026-12-23](digests/2026/12/2026-12-23.md)
- [2026-12-22](digests/2026/12/2026-12-22.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 18 digests

Weekly roll-ups: [2026-W52](weekly/2026-W52.md) · [2026-W51](weekly/2026-W51.md) · [2026-W50](weekly/2026-W50.md)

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
