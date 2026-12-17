<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-17" src="https://img.shields.io/badge/updated-2026--12--17-257de0?style=flat-square">
<img alt="items tracked: 301" src="https://img.shields.io/badge/items%20tracked-301-00b894?style=flat-square">
<img alt="days running: 7" src="https://img.shields.io/badge/days%20running-7-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-17 · 36 new items · [read the full digest](digests/2026/12/2026-12-17.md)</sub>

> **LLMs, Reasoning and Agents led today's coverage.**
>
> - Hacker News: Gemini Titanium
> - arXiv cs.AI: Benchmarking and Advancing Physical Reasoning in Large Language Models Through Agents
> - arXiv cs.CL: When Agreement Breaks: How LLMs Handle Competing Nouns in Center Embedding

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | Hacker News · 709 pts | `LLMs` |
| 2 | [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | Hacker News · 522 pts | `Open models` |
| 3 | [Benchmarking and Advancing Physical Reasoning in Large Language Models Through Agents](https://arxiv.org/abs/2612.25837) | arXiv cs.AI | `LLMs` `Agents` `Evals` |
| 4 | [Toy Challenge: How Well Have Visual Agents Mastered Basic Action Abilities?](https://arxiv.org/abs/2612.26079) | arXiv cs.AI | `Agents` `Evals` `Reasoning` |
| 5 | [When Agreement Breaks: How LLMs Handle Competing Nouns in Center Embedding](https://arxiv.org/abs/2612.25450) | arXiv cs.CL | `LLMs` `RAG` `Evals` |

## Trends

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img alt="Topic share over the last 30 days" src="assets/trend.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/heatmap-dark.svg">
  <img alt="Weekly topic heatmap" src="assets/heatmap.svg" width="100%">
</picture>

<sub>Rising and cooling topics appear once there are two full weeks of data (7 days so far).</sub>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 301 items |
|---|---:|
| LLMs | 49% |
| Agents | 41% |
| Evals | 30% |
| Efficiency | 23% |
| Open models | 21% |
| Reasoning | 18% |
| Fine-tuning | 17% |
| Multimodal | 15% |
| Safety | 15% |
| Coding | 13% |
| Robotics | 10% |
| RAG | 7% |

</details>

## Most mentioned this week

**OpenAI** `41` · **Google** `39` · **Anthropic** `20` · **Hugging Face** `8` · **NVIDIA** `8` · **DeepSeek** `8` · **Meta** `7` · **Qwen** `7` · **Microsoft** `4` · **Mistral** `3`

## Archive

**Latest weekly roll-up:** [2026-W50](weekly/2026-W50.md)

- [2026-12-17](digests/2026/12/2026-12-17.md)
- [2026-12-16](digests/2026/12/2026-12-16.md)
- [2026-12-15](digests/2026/12/2026-12-15.md)
- [2026-12-14](digests/2026/12/2026-12-14.md)
- [2026-12-13](digests/2026/12/2026-12-13.md)
- [2026-12-12](digests/2026/12/2026-12-12.md)
- [2026-12-11](digests/2026/12/2026-12-11.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 7 digests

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
