"""SVG charts for the README, built as strings with the standard library.

Every chart is rendered twice (light / dark) and embedded with <picture> so it matches
the viewer's GitHub theme. Palette: fixed categorical order, validated for colour-vision
deficiency on both GitHub surfaces (#ffffff, #0d1117). Lines also carry end labels, so
identity never depends on colour alone.
"""

import datetime as dt
from collections import Counter, defaultdict
from xml.sax.saxutils import escape

from .config import HEATMAP_WEEKS, TOPICS, TREND_DAYS

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

THEMES = {
    "light": {
        "text": "#1f2328", "muted": "#656d76", "grid": "#e7e7e7", "axis": "#c2c2c2",
        "empty": "#ebedf0",
        "series": ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"],
        "seq": ["#b6d5f8", "#84b9f3", "#519ced", "#2370cd", "#0f4a96"],
    },
    "dark": {
        "text": "#e6edf3", "muted": "#8b949e", "grid": "#30363d", "axis": "#474747",
        "empty": "#161b22",
        "series": ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b"],
        "seq": ["#0e3d7e", "#1757ac", "#2370cd", "#338ced", "#84b9f3"],
    },
}


def _svg(w: int, h: int, body: list[str], label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label, {chr(34): "&quot;"})}" font-family="{FONT}">\n'
            + "\n".join(body) + "\n</svg>\n")


def _text(x, y, s, fill, size=12, anchor="start", weight="normal") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{escape(str(s))}</text>')


def _topics(row: dict) -> list[str]:
    return [t for t in row.get("topics", "").split(";") if t]


def _daily(rows: list[dict]) -> tuple[dict, Counter]:
    """date -> Counter(topic), and date -> item count."""
    per_topic, per_day = defaultdict(Counter), Counter()
    for r in rows:
        d = dt.date.fromisoformat(r["date"])
        per_topic[d].update(_topics(r))
        per_day[d] += 1
    return per_topic, per_day


def _header(title: str, subtitle: str, th: dict) -> list[str]:
    return [_text(0, 20, title, th["text"], 16, weight="600"), _text(0, 40, subtitle, th["muted"], 12)]


# ---------------------------------------------------------------- trend lines
def trend_svg(rows: list[dict], today: dt.date, theme: str = "light") -> str:
    th = THEMES[theme]
    per_topic, per_day = _daily(rows)
    days = [today - dt.timedelta(days=n) for n in reversed(range(TREND_DAYS))]
    data_days = [d for d in days if per_day[d]]
    if len(data_days) < 3:
        return _share_bars(rows, th, len({dt.date.fromisoformat(r["date"]) for r in rows}))

    window_counts = Counter()
    for d in days:
        window_counts.update(per_topic[d])
    series_topics = [t for t, _ in window_counts.most_common(5)]

    def rolling(d: dt.date, topic: str) -> float | None:
        span = [d - dt.timedelta(days=k) for k in range(7)]
        n = sum(per_day[x] for x in span)
        return None if not n or d < data_days[0] else 100 * sum(per_topic[x][topic] for x in span) / n

    series = {t: [rolling(d, t) for d in days] for t in series_topics}
    peak = max((v for vals in series.values() for v in vals if v is not None), default=10)
    ymax = max(10, -(-peak // 10) * 10)

    W, H, L, R, T, B = 840, 340, 44, 120, 84, 30
    pw, ph = W - L - R, H - T - B
    x = lambda i: L + pw * i / (len(days) - 1)
    y = lambda v: T + ph * (1 - v / ymax)

    body = _header("Topic share of daily items",
                   f"7-day rolling share, last {TREND_DAYS} days · top {len(series_topics)} topics", th)
    lx = 0
    for t, color in zip(series_topics, th["series"]):          # legend row
        body.append(f'<rect x="{lx}" y="54" width="12" height="3" rx="1.5" fill="{color}"/>')
        body.append(_text(lx + 16, 60, t, th["text"], 12))
        lx += 26 + 7.5 * len(t)
    for k in range(5):                                         # grid + y labels
        v = ymax * k / 4
        body.append(f'<line x1="{L}" x2="{L + pw}" y1="{y(v):.1f}" y2="{y(v):.1f}" '
                    f'stroke="{th["axis"] if k == 0 else th["grid"]}" stroke-width="1"/>')
        body.append(_text(L - 8, y(v) + 4, f"{v:.0f}%", th["muted"], 11, "end"))
    for i in (0, len(days) // 2, len(days) - 1):              # x labels
        anchor = "start" if i == 0 else "end" if i == len(days) - 1 else "middle"
        body.append(_text(x(i), H - 8, days[i].strftime("%b %d"), th["muted"], 11, anchor))

    ends = []
    for t, color in zip(series_topics, th["series"]):
        pts = [(x(i), y(v)) for i, v in enumerate(series[t]) if v is not None]
        path = " ".join(f"{'M' if j == 0 else 'L'}{px:.1f},{py:.1f}" for j, (px, py) in enumerate(pts))
        body.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2" '
                    f'stroke-linejoin="round" stroke-linecap="round"/>')
        last_x, last_y = pts[-1]
        body.append(f'<circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="4" fill="{color}" '
                    f'stroke="{"#ffffff" if theme == "light" else "#0d1117"}" stroke-width="2"/>')
        ends.append([last_y, t, series[t][-1] or 0])
    ends.sort()                                                 # nudge end labels apart
    for j in range(1, len(ends)):
        ends[j][0] = max(ends[j][0], ends[j - 1][0] + 15)
    for ly, t, v in ends:
        body.append(_text(L + pw + 10, ly + 4, f"{t} {v:.0f}%", th["text"], 12))
    return _svg(W, H, body, "Line chart of topic share over the last 30 days")


def _share_bars(rows: list[dict], th: dict, n_days: int) -> str:
    """Placeholder until there is enough history for trend lines."""
    counts = Counter(t for r in rows for t in _topics(r))
    n = len(rows) or 1
    ranked = [t for t in sorted(TOPICS, key=lambda t: -counts[t]) if counts[t]][:8]
    W, rowh, L, T = 840, 24, 110, 62
    H = T + rowh * max(len(ranked), 1) + 10
    body = _header("Topic share so far",
                   f"{n_days} day{'s' * (n_days != 1)} of data · trend lines appear after 3 days", th)
    if not ranked:
        body.append(_text(0, T + 14, "Collecting data…", th["muted"], 12))
    top = max((counts[t] for t in ranked), default=1)
    for k, t in enumerate(ranked):
        yy = T + k * rowh
        w = 600 * counts[t] / top
        body.append(_text(L - 10, yy + 14, t, th["text"], 12, "end"))
        body.append(f'<rect x="{L}" y="{yy + 3}" width="{w:.1f}" height="14" rx="3" fill="{th["series"][0]}"/>')
        body.append(_text(L + w + 8, yy + 14, f"{100 * counts[t] / n:.0f}%", th["text"], 12))
    return _svg(W, H, body, "Bar chart of topic share so far")


# ---------------------------------------------------------------- heatmap
def heatmap_svg(rows: list[dict], today: dt.date, theme: str = "light") -> str:
    th = THEMES[theme]
    monday = today - dt.timedelta(days=today.weekday())
    weeks = [monday - dt.timedelta(weeks=n) for n in reversed(range(HEATMAP_WEEKS))]
    counts, items = defaultdict(Counter), Counter()
    for r in rows:
        d = dt.date.fromisoformat(r["date"])
        wk = d - dt.timedelta(days=d.weekday())
        counts[wk].update(_topics(r))
        items[wk] += 1
    total = Counter()
    for wk in weeks:
        total.update(counts[wk])
    order = sorted(TOPICS, key=lambda t: -total[t])

    W, gap, L, T, cell_h = 840, 3, 110, 78, 22
    cell = (W - L - 10) / HEATMAP_WEEKS - gap          # wide cells fill the README width
    H = T + len(order) * (cell_h + gap) + 40
    shares = [counts[w][t] / items[w] for w in weeks if items[w] for t in order]
    hi = max(shares, default=0) or 1

    body = _header("Weekly topic heatmap", f"Share of items per week · last {HEATMAP_WEEKS} weeks", th)
    for j, wk in enumerate(weeks):
        if j % 3 == 0 or j == len(weeks) - 1:
            body.append(_text(L + j * (cell + gap) + cell / 2, T - 10, wk.strftime("%b %d"),
                              th["muted"], 10, "middle"))
    for i, t in enumerate(order):
        yy = T + i * (cell_h + gap)
        body.append(_text(L - 10, yy + cell_h / 2 + 4, t, th["text"], 12, "end"))
        for j, wk in enumerate(weeks):
            if items[wk] and counts[wk][t]:
                share = counts[wk][t] / items[wk]
                fill = th["seq"][min(4, int(share / hi * 5))]
                tip = f"{t}, week of {wk:%b %d}: {100 * share:.0f}% of {items[wk]} items"
            else:
                fill, tip = th["empty"], f"{t}, week of {wk:%b %d}: no mentions"
            body.append(f'<rect x="{L + j * (cell + gap):.1f}" y="{yy}" width="{cell:.1f}" height="{cell_h}" '
                        f'rx="3" fill="{fill}"><title>{escape(tip)}</title></rect>')
    ly = H - 18                                                  # Less ▢▢▢▢▢ More
    lx = W - 20 - 5 * (12 + 3) - 40
    body.append(_text(lx - 6, ly + 10, "Less", th["muted"], 11, "end"))
    for k, c in enumerate([th["empty"]] + th["seq"][:4]):
        body.append(f'<rect x="{lx + k * 15}" y="{ly}" width="12" height="12" rx="2" fill="{c}"/>')
    body.append(_text(lx + 5 * 15 + 4, ly + 10, "More", th["muted"], 11))
    return _svg(W, H, body, "Heatmap of weekly topic share")


# ---------------------------------------------------------------- sources
def sources_svg(rows: list[dict], today: dt.date, theme: str = "light") -> str:
    th = THEMES[theme]
    since = today - dt.timedelta(days=TREND_DAYS - 1)
    counts = Counter(r["source"] for r in rows if dt.date.fromisoformat(r["date"]) >= since)
    ranked = counts.most_common()
    W, rowh, L, T = 840, 24, 140, 62
    H = T + rowh * max(len(ranked), 1) + 10
    body = _header("Items per source", f"Last {TREND_DAYS} days", th)
    top = max(counts.values(), default=1)
    for k, (src, n) in enumerate(ranked):
        yy = T + k * rowh
        w = 560 * n / top
        body.append(_text(L - 10, yy + 14, src, th["text"], 12, "end"))
        body.append(f'<rect x="{L}" y="{yy + 3}" width="{w:.1f}" height="14" rx="3" fill="{th["series"][0]}"/>')
        body.append(_text(L + w + 8, yy + 14, n, th["text"], 12))
    return _svg(W, H, body, "Bar chart of items per source")


# ---------------------------------------------------------------- banner
def banner_svg() -> str:
    body = [
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#0f4a96"/><stop offset="0.55" stop-color="#257de0"/>'
        '<stop offset="1" stop-color="#6a4ce2"/></linearGradient></defs>',
        '<rect width="840" height="170" rx="14" fill="url(#g)"/>',
    ]
    # Decorative sparkline motif
    pts = [(560 + i * 24, 120 - h) for i, h in enumerate([10, 24, 18, 40, 32, 58, 46, 70, 64, 88, 80])]
    body.append('<path d="' + " ".join(f"{'M' if i == 0 else 'L'}{px},{py}" for i, (px, py) in enumerate(pts))
                + '" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    body.append(f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="6" fill="#ffffff"/>')
    body.append(_text(40, 78, "AI-TrendTracker", "#ffffff", 38, weight="700"))
    body.append(_text(40, 112, "What the AI field published and discussed, every day.", "#e6edf3", 17))
    body.append(_text(40, 140, "arXiv · Hugging Face · Hacker News · GitHub Trending · OpenAI · Google AI",
                      "#cce3fd", 13))
    return _svg(840, 170, body, "AI-TrendTracker banner")


def write_all(rows: list[dict], today: dt.date, out_dir) -> list[str]:
    """Render every chart in both themes. Returns the file names written."""
    out_dir.mkdir(exist_ok=True)
    written = []
    for name, fn in (("trend", trend_svg), ("heatmap", heatmap_svg), ("sources", sources_svg)):
        for theme in ("light", "dark"):
            fname = f"{name}.svg" if theme == "light" else f"{name}-dark.svg"
            (out_dir / fname).write_text(fn(rows, today, theme), encoding="utf-8")
            written.append(fname)
    (out_dir / "banner.svg").write_text(banner_svg(), encoding="utf-8")
    return written + ["banner.svg"]
