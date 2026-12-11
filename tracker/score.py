"""Rank items across sources and measure which topics are rising or cooling."""

import datetime as dt
import math
from collections import Counter

from .config import SOURCE_WEIGHTS, TOP_N, TOP_PER_SOURCE, TOPICS
from .feeds import Item


def score(item: Item) -> float:
    """Source weight + topic relevance (capped, so keyword-stuffed READMEs don't win) + engagement."""
    s = SOURCE_WEIGHTS.get(item.source, 1.0)
    s += 0.5 * min(len(item.topics), 4)
    if item.points:
        s += math.log2(1 + item.points) / 5      # 100 pts ≈ +1.3, 1000 pts ≈ +2.0
    if item.comments:
        s += math.log2(1 + item.comments) / 10
    return round(s, 2)


def top_items(items: list, n: int = TOP_N, per_source: int = TOP_PER_SOURCE, key=lambda i: i.score) -> list:
    """Highest scores first, at most `per_source` from any one source."""
    picked, per = [], Counter()
    for it in sorted(items, key=key, reverse=True):
        src = it.source if hasattr(it, "source") else it["source"]
        if per[src] < per_source:
            picked.append(it)
            per[src] += 1
        if len(picked) == n:
            break
    return picked


def topic_shares(rows: list[dict], start: dt.date, end: dt.date) -> tuple[dict[str, float], int]:
    """Share of items mentioning each topic for start <= date <= end. Returns (shares, item count)."""
    window = [r for r in rows if start <= dt.date.fromisoformat(r["date"]) <= end]
    counts = Counter(t for r in window for t in r["topics"].split(";") if t)
    n = len(window)
    return ({t: counts[t] / n for t in TOPICS} if n else {t: 0.0 for t in TOPICS}), n


def movers(rows: list[dict], today: dt.date, min_items: int = 20) -> list[tuple[str, float, float]] | None:
    """(topic, this-7-days share, change in percentage points) vs the previous 7 days.

    Returns None until both windows have enough items to compare fairly.
    """
    cur, n_cur = topic_shares(rows, today - dt.timedelta(days=6), today)
    prev, n_prev = topic_shares(rows, today - dt.timedelta(days=13), today - dt.timedelta(days=7))
    if n_cur < min_items or n_prev < min_items:
        return None
    out = [(t, cur[t], (cur[t] - prev[t]) * 100) for t in TOPICS]
    return sorted(out, key=lambda x: x[2], reverse=True)
