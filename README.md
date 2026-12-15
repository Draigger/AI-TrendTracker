<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-15" src="https://img.shields.io/badge/updated-2026--12--15-257de0?style=flat-square">
<img alt="items tracked: 224" src="https://img.shields.io/badge/items%20tracked-224-00b894?style=flat-square">
<img alt="days running: 5" src="https://img.shields.io/badge/days%20running-5-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-15 · 49 new items · [read the full digest](digests/2026/12/2026-12-15.md)</sub>

> **LLMs, Agents and Evals led today's coverage.**
>
> - Hacker News: Ask HN: How do I stop getting dumber
> - GitHub Trending: beenuar/AiSOC
> - arXiv cs.AI: Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | Hacker News · 512 pts | `Agents` |
| 2 | [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | Hacker News · 274 pts | `LLMs` |
| 3 | [beenuar/AiSOC](https://github.com/beenuar/AiSOC) | GitHub Trending | `LLMs` `Agents` `Reasoning` |
| 4 | [Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions](https://arxiv.org/abs/2612.20965) | arXiv cs.AI | `Evals` `Fine-tuning` `Open models` |
| 5 | [SWE-KERNEL-BENCH: A Live Benchmark for GPU Kernel Generation](https://arxiv.org/abs/2612.21630) | arXiv cs.AI | `Agents` `Evals` `Open models` |

## Trends

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img alt="Topic share over the last 30 days" src="assets/trend.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/heatmap-dark.svg">
  <img alt="Weekly topic heatmap" src="assets/heatmap.svg" width="100%">
</picture>

<sub>Rising and cooling topics appear once there are two full weeks of data (5 days so far).</sub>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 224 items |
|---|---:|
| LLMs | 42% |
| Agents | 41% |
| Evals | 28% |
| Efficiency | 21% |
| Open models | 21% |
| Safety | 15% |
| Multimodal | 13% |
| Fine-tuning | 13% |
| Coding | 13% |
| Reasoning | 12% |
| Robotics | 7% |
| RAG | 7% |

</details>

## Most mentioned this week

**Google** `33` · **OpenAI** `32` · **Anthropic** `16` · **Meta** `7` · **Qwen** `7` · **NVIDIA** `7` · **Hugging Face** `6` · **DeepSeek** `6` · **Microsoft** `3` · **Mistral** `1`

## Archive

**Latest weekly roll-up:** [2026-W50](weekly/2026-W50.md)

- [2026-12-15](digests/2026/12/2026-12-15.md)
- [2026-12-14](digests/2026/12/2026-12-14.md)
- [2026-12-13](digests/2026/12/2026-12-13.md)
- [2026-12-12](digests/2026/12/2026-12-12.md)
- [2026-12-11](digests/2026/12/2026-12-11.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 5 digests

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
