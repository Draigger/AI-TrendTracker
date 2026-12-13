<!-- TRACKER:START -->
<div align="center">

<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">

<a href="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml"><img alt="Daily digest" src="https://github.com/Draigger/AI-TrendTracker/actions/workflows/daily.yml/badge.svg"></a>
<img alt="updated: 2026-12-13" src="https://img.shields.io/badge/updated-2026--12--13-257de0?style=flat-square">
<img alt="items tracked: 125" src="https://img.shields.io/badge/items%20tracked-125-00b894?style=flat-square">
<img alt="days running: 3" src="https://img.shields.io/badge/days%20running-3-f47230?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-6a4ce2?style=flat-square&logo=python">

</div>

## Today in AI

<sub>2026-12-13 · 21 new items · [read the full digest](digests/2026/12/2026-12-13.md)</sub>

> **Agents, LLMs and Open models led today's coverage.**
>
> - Google AI Blog: How agents are reshaping software engineering
> - GitHub Trending: VectifyAI/PageIndex
> - OpenAI News: Perplexity builds and secures AI search with Codex and Daybreak

<sub>Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.</sub>

### Top 5 today

| # | Item | Source | Topics |
|:-:|---|---|---|
| 1 | [How agents are reshaping software engineering](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/) | Google AI Blog | `LLMs` `Agents` `Coding` |
| 2 | [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) | GitHub Trending | `Agents` `RAG` `Reasoning` |
| 3 | [Perplexity builds and secures AI search with Codex and Daybreak](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) | OpenAI News | `LLMs` |
| 4 | [3 Gemini holiday trends — and prompts to try](https://blog.google/innovation-and-ai/products/gemini-app/holiday-trends-tips-prompts-2026/) | Google AI Blog | `LLMs` |
| 5 | [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) | GitHub Trending | `Fine-tuning` `Open models` |

## Trends

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img alt="Topic share over the last 30 days" src="assets/trend.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/heatmap-dark.svg">
  <img alt="Weekly topic heatmap" src="assets/heatmap.svg" width="100%">
</picture>

<sub>Rising and cooling topics appear once there are two full weeks of data (3 days so far).</sub>

<details>
<summary>Chart data: topic share, last 7 days</summary>

| Topic | Share of 125 items |
|---|---:|
| Agents | 40% |
| LLMs | 37% |
| Evals | 22% |
| Open models | 21% |
| Safety | 14% |
| Efficiency | 13% |
| Coding | 10% |
| Fine-tuning | 10% |
| Multimodal | 8% |
| Reasoning | 6% |
| RAG | 6% |
| Robotics | 6% |

</details>

## Most mentioned this week

**OpenAI** `23` · **Google** `21` · **Anthropic** `12` · **Hugging Face** `6` · **Qwen** `4` · **NVIDIA** `3` · **DeepSeek** `3` · **Meta** `2`

## Archive

- [2026-12-13](digests/2026/12/2026-12-13.md)
- [2026-12-12](digests/2026/12/2026-12-12.md)
- [2026-12-11](digests/2026/12/2026-12-11.md)

<details>
<summary>All digests by month</summary>

- [December 2026](digests/2026/12) · 3 digests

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
