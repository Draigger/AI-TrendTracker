<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-14" src="https://img.shields.io/badge/updated-2026--12--14-257de0?style=flat-square">
<img alt="items tracked: 175" src="https://img.shields.io/badge/items%20tracked-175-00b894?style=flat-square">
<img alt="days running: 4" src="https://img.shields.io/badge/days%20running-4-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-14 · 50 new items · [read the full digest](digests/2026/12/2026-12-14.md)</sub>

> **Recent developments feature new model releases alongside agentic recursive self-improvement frameworks for robotic control and AI infrastructure.**
>
> - DeepSeek released DeepSeek-v4.1-Flash-1214, prompting developer benchmark discussions regarding its updated latency and inference efficiency.
> - Google introduced Gemini Agent, while the ReCaP and Thinker-RSI papers present self-improving agentic harnesses for robotics manipulation and control loops.
> - Research in RSInfer and RedRSI-RL demonstrates how coding agents can recursively optimize post-training workflows, GPU kernels, and inference engines.

<sub>Summary written by Gemini from today's top-ranked items.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | Hacker News · 1434 pts | `Open models` |
| 2 | [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | Hacker News · 1463 pts | `Open models` |
| 3 | [CALM: Construct Alignment in Language Models](https://arxiv.org/abs/2612.17769) | arXiv cs.AI | `LLMs` `Evals` `Multimodal` |
| 4 | [Evaluating Parallelism Strategies in LLM Inference via Performance Modeling and Benchmarking](https://arxiv.org/abs/2612.17570) | arXiv cs.AI | `LLMs` `Agents` `Evals` |
| 5 | [Manifold Recrystallization: Phase Transitions, Geometric Barriers, and Capability Survival in Large Language Models](https://arxiv.org/abs/2612.17909) | arXiv cs.CL | `LLMs` `Reasoning` `Fine-tuning` |

## Trends

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img alt="Topic share over the last 30 days" src="assets/trend.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/heatmap-dark.svg">
  <img alt="Weekly topic heatmap" src="assets/heatmap.svg" width="100%">
</picture>

<sub>Rising and cooling topics appear once there are two full weeks of data (4 days so far).</sub>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 175 items |
|---|---:|
| Agents | 39% |
| LLMs | 39% |
| Evals | 25% |
| Open models | 21% |
| Efficiency | 20% |
| Safety | 14% |
| Multimodal | 13% |
| Fine-tuning | 13% |
| Coding | 11% |
| Reasoning | 9% |
| RAG | 7% |
| Robotics | 7% |

</details>

## Most mentioned this week

**Google** `29` · **OpenAI** `28` · **Anthropic** `14` · **Hugging Face** `6` · **Qwen** `5` · **NVIDIA** `5` · **DeepSeek** `5` · **Meta** `4` · **Microsoft** `2` · **Mistral** `1`

## Archive

**Latest weekly roll-up:** [2026-W50](weekly/2026-W50.md)

- [2026-12-14](digests/2026/12/2026-12-14.md)
- [2026-12-13](digests/2026/12/2026-12-13.md)
- [2026-12-12](digests/2026/12/2026-12-12.md)
- [2026-12-11](digests/2026/12/2026-12-11.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 4 digests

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
