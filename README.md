<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-20" src="https://img.shields.io/badge/updated-2026--12--20-257de0?style=flat-square">
<img alt="items tracked: 373" src="https://img.shields.io/badge/items%20tracked-373-00b894?style=flat-square">
<img alt="days running: 10" src="https://img.shields.io/badge/days%20running-10-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-20 · 12 new items · [read the full digest](digests/2026/12/2026-12-20.md)</sub>

> **Developers are focusing on open-source agent tooling, alternative inference serving, and licensing restrictions around frontier models like Claude.**
>
> - Developers introduced the MITNC-1.0 license prohibiting Claude training, amid reports of Anthropic Claude Opus 5.5 refusing biology-related coding tasks.
> - OpenAI models accelerated inference on Etched chips, optimizing a Kimi-K3 kernel in 28 hours to reach 97 percent of peak performance.
> - FlashML released FreeToken for running large models locally, while providers deployed DeepSeek v4.1 Flash reaching 812 tokens per second.

<sub>Summary written by Gemini from today's top-ranked items.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) | Hacker News · 1891 pts | `LLMs` |
| 2 | [Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353) | Hacker News · 1446 pts | `LLMs` |
| 3 | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | GitHub Trending | `LLMs` `Agents` `Coding` |
| 4 | [openbq-org/OpenBB](https://github.com/openbq-org/OpenBB) | GitHub Trending | `Agents` `Open models` `Coding` |
| 5 | [From better models to faster inference with Etched](https://openai.com/index/faster-inference-with-etched) | OpenAI News | `Efficiency` |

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
| LLMs | 57% | +20.1 pts |
| Reasoning | 24% | +17.8 pts |
| Efficiency | 28% | +15.4 pts |

</td><td valign="top">

**📉 Cooling**

| Topic | Share | Change |
|---|---:|---:|
| Safety | 12% | -1.9 pts |

</td></tr></table>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 248 items |
|---|---:|
| LLMs | 57% |
| Agents | 41% |
| Evals | 29% |
| Efficiency | 28% |
| Reasoning | 24% |
| Open models | 23% |
| Fine-tuning | 21% |
| Multimodal | 17% |
| Coding | 16% |
| Safety | 12% |
| Robotics | 10% |
| RAG | 6% |

</details>

## Most mentioned this week

**OpenAI** `34` · **Google** `26` · **Anthropic** `20` · **NVIDIA** `8` · **DeepSeek** `8` · **Meta** `5` · **Microsoft** `5` · **Mistral** `5` · **Qwen** `5` · **Hugging Face** `3`

## Archive

**Latest weekly roll-up:** [2026-W50](weekly/2026-W50.md)

- [2026-12-20](digests/2026/12/2026-12-20.md)
- [2026-12-19](digests/2026/12/2026-12-19.md)
- [2026-12-18](digests/2026/12/2026-12-18.md)
- [2026-12-17](digests/2026/12/2026-12-17.md)
- [2026-12-16](digests/2026/12/2026-12-16.md)
- [2026-12-15](digests/2026/12/2026-12-15.md)
- [2026-12-14](digests/2026/12/2026-12-14.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 10 digests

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
