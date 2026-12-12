<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-12" src="https://img.shields.io/badge/updated-2026--12--12-257de0?style=flat-square">
<img alt="items tracked: 104" src="https://img.shields.io/badge/items%20tracked-104-00b894?style=flat-square">
<img alt="days running: 2" src="https://img.shields.io/badge/days%20running-2-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-12 · 39 new items · [read the full digest](digests/2026/12/2026-12-12.md)</sub>

> **Today's releases and papers focus on frontier reasoning models, autonomous agent frameworks, and real-time robotic control systems.**
>
> - OpenAI announced GPT-6.3 Astra, a new language model designed for complex analytical and computational workloads.
> - A paper on ARC-AGI-2 and ARC-AGI-3 benchmark agents demonstrated competitive offline performance using the open-source Qwen3.8-Flash-Next model.
> - Recent papers introduced DriveVerse for controllable driving simulation, SEEK-MATH for collaborative mathematical theorem proving, and Real-Time VLAs for low-latency robotic control.

<sub>Summary written by Gemini from today's top-ranked items.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | Hacker News · 1667 pts | `LLMs` |
| 2 | [DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation](https://arxiv.org/abs/2612.17071) | arXiv cs.AI | `Agents` `Evals` `Multimodal` |
| 3 | [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132) | arXiv cs.AI | `Multimodal` `Safety` `Efficiency` |
| 4 | [elder-plinius/OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS) | GitHub Trending | `LLMs` `Open models` `Safety` |
| 5 | [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | GitHub Trending | `LLMs` `Agents` `Coding` |

## Trends

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img alt="Topic share over the last 30 days" src="assets/trend.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/heatmap-dark.svg">
  <img alt="Weekly topic heatmap" src="assets/heatmap.svg" width="100%">
</picture>

<sub>Rising and cooling topics appear once there are two full weeks of data (2 days so far).</sub>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 104 items |
|---|---:|
| Agents | 44% |
| LLMs | 40% |
| Evals | 26% |
| Open models | 22% |
| Safety | 17% |
| Efficiency | 14% |
| Coding | 12% |
| Fine-tuning | 10% |
| Reasoning | 7% |
| Multimodal | 7% |
| Robotics | 7% |
| RAG | 6% |

</details>

## Most mentioned this week

**OpenAI** `17` · **Google** `16` · **Anthropic** `11` · **Qwen** `4` · **Hugging Face** `3` · **NVIDIA** `3` · **DeepSeek** `3` · **Meta** `2`

## Archive

- [2026-12-12](digests/2026/12/2026-12-12.md)
- [2026-12-11](digests/2026/12/2026-12-11.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 2 digests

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
