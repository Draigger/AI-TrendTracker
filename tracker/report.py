"""Write the daily digest and weekly roll-up, keep the dataset, and render the README."""

import csv
import datetime as dt
import json
import os
from collections import Counter
from pathlib import Path
from urllib.parse import quote

from . import score as scoring
from .config import ENTITIES, RECENT_DIGESTS_IN_README, TOPICS
from .feeds import Item
from .summarize import Summary

ROOT = Path(__file__).resolve().parent.parent
DATA_CSV = ROOT / "data" / "items.csv"
LATEST_JSON = ROOT / "data" / "latest.json"
DIGEST_DIR = ROOT / "digests"
WEEKLY_DIR = ROOT / "weekly"
ASSETS = ROOT / "assets"
README = ROOT / "README.md"
REPO = os.environ.get("GITHUB_REPOSITORY", "Draigger/AI-TrendTracker")

FIELDS = ["date", "source", "title", "url", "topics", "entities", "score", "points"]
RENAMED_SOURCES = {"Hacker News (100+ points)": "Hacker News", "GitHub Trending (Python)": "GitHub Trending"}
START, END = "<!-- TRACKER:START -->", "<!-- TRACKER:END -->"


# ---------------------------------------------------------------- dataset
def ensure_schema() -> None:
    """Upgrade an older items.csv in place: add new columns, apply source renames."""
    if not DATA_CSV.exists():
        return
    with DATA_CSV.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header, rows = reader.fieldnames, list(reader)
    if header == FIELDS:
        return
    for r in rows:
        r["source"] = RENAMED_SOURCES.get(r["source"], r["source"])
    _write_rows(rows)


def _write_rows(rows: list[dict]) -> None:
    DATA_CSV.parent.mkdir(exist_ok=True)
    with DATA_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, restval="", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def load_rows() -> list[dict]:
    if not DATA_CSV.exists():
        return []
    with DATA_CSV.open(newline="", encoding="utf-8") as f:
        return [{k: (v or "") for k, v in r.items() if k} for r in csv.DictReader(f)]


def append_rows(day: dt.date, items: list[Item]) -> None:
    new_file = not DATA_CSV.exists()
    DATA_CSV.parent.mkdir(exist_ok=True)
    with DATA_CSV.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        for i in items:
            w.writerow({"date": day.isoformat(), "source": i.source, "title": i.title, "url": i.url,
                        "topics": ";".join(i.topics), "entities": ";".join(i.entities),
                        "score": i.score, "points": "" if i.points is None else i.points})


def save_latest(day: dt.date, items: list[Item], summary: Summary, model: str) -> None:
    top = scoring.top_items(items)
    LATEST_JSON.write_text(json.dumps({
        "date": day.isoformat(), "items": len(items),
        "summary": {"theme": summary.theme, "takeaways": summary.takeaways, "by": summary.by,
                    "model": model if summary.by == "gemini" else None},
        "top": [{"title": i.title, "url": i.url, "source": i.source, "topics": i.topics,
                 "points": i.points} for i in top],
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_latest() -> dict | None:
    return json.loads(LATEST_JSON.read_text(encoding="utf-8")) if LATEST_JSON.exists() else None


# ---------------------------------------------------------------- helpers
def md_escape(text: str) -> str:
    return text.replace("[", "\\[").replace("]", "\\]").replace("|", "\\|")


def digest_path(day: dt.date) -> Path:
    return DIGEST_DIR / f"{day:%Y}" / f"{day:%m}" / f"{day.isoformat()}.md"


def all_digests() -> list[Path]:
    return sorted(DIGEST_DIR.rglob("*.md"), key=lambda p: p.stem, reverse=True)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def tags(topics: list[str]) -> str:
    return " ".join(f"`{t}`" for t in topics)


def spark(series: list[float]) -> str:
    bars = "▁▂▃▄▅▆▇█"
    hi = max(series, default=0) or 1
    return "".join(bars[round(n / hi * (len(bars) - 1))] for n in series)


def picture(name: str, alt: str) -> str:
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">\n'
            f'  <img alt="{alt}" src="assets/{name}.svg" width="100%">\n</picture>')


def badge(label: str, message: str, color: str, logo: str = "") -> str:
    q = lambda s: quote(str(s).replace("-", "--").replace("_", "__"), safe="")
    url = f"https://img.shields.io/badge/{q(label)}-{q(message)}-{color}?style=flat-square"
    return f'<img alt="{label}: {message}" src="{url}{"&logo=" + logo if logo else ""}">'


def summary_block(s: dict | Summary) -> list[str]:
    theme = s["theme"] if isinstance(s, dict) else s.theme
    takeaways = s["takeaways"] if isinstance(s, dict) else s.takeaways
    by = s["by"] if isinstance(s, dict) else s.by
    lines = [f"> **{theme}**", ">"] + [f"> - {t}" for t in takeaways]
    note = ("Summary written by Gemini from today's top-ranked items." if by == "gemini"
            else "Keyword summary · add a `GEMINI_API_KEY` secret for AI-written takeaways.")
    return lines + ["", f"<sub>{note}</sub>"]


# ---------------------------------------------------------------- daily digest
def write_digest(day: dt.date, items: list[Item], failed: list[str], summary: Summary) -> Path:
    path = digest_path(day)
    previous = next((p for p in all_digests() if p.stem < day.isoformat()), None)
    counts = Counter(t for i in items for t in i.topics)
    sources = list(dict.fromkeys(i.source for i in items))

    lines = [f"# AI Digest · {day:%A, %b %d %Y}", "",
             f"**{len(items)} items** from {len(sources)} sources"
             + (f" · [← previous](../../{previous.parent.parent.name}/{previous.parent.name}/{previous.name})"
                if previous else "") + " · [all digests](../../../README.md#archive)", "",
             "## Today in AI", ""] + summary_block(summary)

    lines += ["", "## Top 5", ""]
    for n, i in enumerate(scoring.top_items(items), 1):
        extra = f" · {i.points} points" if i.points else ""
        lines.append(f"{n}. **[{md_escape(i.title)}]({i.url})**  \n   {i.source}{extra} · {tags(i.topics)}")

    if counts:
        lines += ["", "## Topics today", "",
                  " · ".join(f"**{t}** {n}" for t, n in counts.most_common())]

    lines += ["", "## By source", ""]
    for src in sources:
        group = [i for i in items if i.source == src]
        lines += [f"<details>\n<summary><b>{src}</b> · {len(group)} items</summary>", ""]
        for i in group:
            extra = f" · {i.points} pts" if i.points else ""
            lines.append(f"- [{md_escape(i.title)}]({i.url}){extra} {tags(i.topics)}".rstrip())
        lines += ["", "</details>", ""]

    if failed:
        lines += [f"<sub>Unavailable today: {', '.join(failed)}</sub>", ""]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return path


# ---------------------------------------------------------------- weekly roll-up
def write_weekly(rows: list[dict], monday: dt.date) -> Path | None:
    """Roll-up for the ISO week starting `monday`. Skips weeks with no data or already written."""
    sunday = monday + dt.timedelta(days=6)
    year, week, _ = monday.isocalendar()
    path = WEEKLY_DIR / f"{year}-W{week:02d}.md"
    week_rows = [r for r in rows if monday <= dt.date.fromisoformat(r["date"]) <= sunday]
    if path.exists() or not week_rows:
        return None

    cur, n = scoring.topic_shares(rows, monday, sunday)
    prev, n_prev = scoring.topic_shares(rows, monday - dt.timedelta(days=7), monday - dt.timedelta(days=1))
    days = len({r["date"] for r in week_rows})
    lines = [f"# Week {week}, {year} · {monday:%b %d} – {sunday:%b %d}", "",
             f"**{n} items** across {days} daily digests.", "", "## Top 10 of the week", ""]
    top = scoring.top_items(week_rows, n=10, per_source=3, key=lambda r: float(r.get("score") or 0))
    for k, r in enumerate(top, 1):
        lines.append(f"{k}. [{md_escape(r['title'])}]({r['url']}) · {r['source']}")

    lines += ["", "## Topics", "", "| Topic | Share | vs last week |", "|---|---:|---:|"]
    for t in sorted(TOPICS, key=lambda t: -cur[t]):
        delta = f"{(cur[t] - prev[t]) * 100:+.1f} pts" if n_prev else "–"
        lines.append(f"| {t} | {cur[t] * 100:.0f}% | {delta} |")

    ents = Counter(e for r in week_rows for e in r.get("entities", "").split(";") if e)
    if ents:
        lines += ["", "## Most mentioned", "", " · ".join(f"**{e}** {c}" for e, c in ents.most_common(8))]
    WEEKLY_DIR.mkdir(exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


# ---------------------------------------------------------------- README
def update_readme(today: dt.date, rows: list[dict]) -> None:
    latest = load_latest()
    digests = all_digests()
    days = len({r["date"] for r in rows})
    out = [START, '<div align="center">', "",
           '<img src="assets/banner.svg" alt="AI-TrendTracker: what the AI field published and discussed, every day" width="100%">',
           "",
           f'<a href="https://github.com/{REPO}/actions/workflows/daily.yml">'
           f'<img alt="Daily digest" src="https://github.com/{REPO}/actions/workflows/daily.yml/badge.svg"></a>',
           badge("updated", today.isoformat(), "257de0"),
           badge("items tracked", f"{len(rows):,}", "00b894"),
           badge("days running", days, "f47230"),
           badge("dependencies", "none", "6a4ce2", "python"),
           "", "</div>", ""]

    if latest:
        latest_path = digest_path(dt.date.fromisoformat(latest["date"]))
        out += [f"## Today in AI", "", f"<sub>{latest['date']} · {latest['items']} new items · "
                f"[read the full digest]({rel(latest_path)})</sub>", ""]
        out += summary_block(latest["summary"]) + [""]
        out += ["### Top 5 today", "", "| # | Item | Source | Topics |", "|:-:|---|---|---|"]
        for n, t in enumerate(latest["top"], 1):
            src = t["source"] + (f" · {t['points']} pts" if t.get("points") else "")
            out.append(f"| {n} | [{md_escape(t['title'])}]({t['url']}) | {src} | {tags(t['topics'][:3])} |")
        out.append("")

    out += ["## Trends", "", picture("trend", "Topic share over the last 30 days"), "",
            picture("heatmap", "Weekly topic heatmap"), ""]
    mv = scoring.movers(rows, today)
    if mv:
        rising = [m for m in mv if m[2] > 0][:3]
        cooling = [m for m in reversed(mv) if m[2] < 0][:3]
        fmt = lambda m: f"| {m[0]} | {m[1] * 100:.0f}% | {m[2]:+.1f} pts |"
        out += ["<table><tr><td valign=\"top\">", "", "**📈 Rising** (7 days vs prior 7)", "",
                "| Topic | Share | Change |", "|---|---:|---:|"] + [fmt(m) for m in rising] + \
               ["", "</td><td valign=\"top\">", "", "**📉 Cooling**", "",
                "| Topic | Share | Change |", "|---|---:|---:|"] + [fmt(m) for m in cooling] + \
               ["", "</td></tr></table>", ""]
    else:
        out += [f"<sub>Rising and cooling topics appear once there are two full weeks of data "
                f"({days} day{'s' * (days != 1)} so far).</sub>", ""]

    # Accessible table view of the chart data
    week, n_week = scoring.topic_shares(rows, today - dt.timedelta(days=6), today)
    out += ["<details>", "<summary>Chart data: topic share, last 7 days</summary>", "",
            f"| Topic | Share of {n_week} items |", "|---|---:|"]
    out += [f"| {t} | {week[t] * 100:.0f}% |" for t in sorted(TOPICS, key=lambda t: -week[t])]
    out += ["", "</details>", ""]

    since = today - dt.timedelta(days=6)
    ents = Counter(e for r in rows if dt.date.fromisoformat(r["date"]) >= since
                   for e in r.get("entities", "").split(";") if e)
    if ents:
        out += ["## Most mentioned this week", "",
                " · ".join(f"**{e}** `{c}`" for e, c in ents.most_common(len(ENTITIES))), ""]

    out += ["## Archive", ""]
    weeklies = sorted(WEEKLY_DIR.glob("*.md"), reverse=True) if WEEKLY_DIR.exists() else []
    if weeklies:
        out += [f"**Latest weekly roll-up:** [{weeklies[0].stem}]({rel(weeklies[0])})", ""]
    out += [f"- [{p.stem}]({rel(p)})" for p in digests[:RECENT_DIGESTS_IN_README]]
    months = Counter(p.parent for p in digests)
    if months:
        out += ["", "<details>", "<summary>All digests by month</summary>", ""]
        out += [f"- [{dt.date(int(m.parent.name), int(m.name), 1):%B %Y}]({rel(m)}) · {c} digest{'s' * (c != 1)}"
                for m, c in sorted(months.items(), key=lambda x: rel(x[0]), reverse=True)]
        if weeklies:
            out += ["", "Weekly roll-ups: " + " · ".join(f"[{p.stem}]({rel(p)})" for p in weeklies)]
        out += ["", "</details>"]
    out += ["", "<details>", "<summary>Items per source, last 30 days</summary>", "",
            picture("sources", "Items per source over the last 30 days"), "", "</details>", "", END]

    text = README.read_text(encoding="utf-8")
    before, _, rest = text.partition(START)
    _, _, after = rest.partition(END)
    README.write_text(before + "\n".join(out) + after, encoding="utf-8")
