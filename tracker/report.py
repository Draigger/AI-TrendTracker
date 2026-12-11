"""Write the daily digest, append the dataset, and refresh the README."""

import csv
import datetime as dt
from collections import Counter
from pathlib import Path

from .config import RECENT_DIGESTS_IN_README, TOPICS, TREND_WEEKS
from .feeds import Item

ROOT = Path(__file__).resolve().parent.parent
DATA_CSV = ROOT / "data" / "items.csv"
DIGEST_DIR = ROOT / "digests"
README = ROOT / "README.md"
FIELDS = ["date", "source", "title", "url", "topics"]
START, END = "<!-- TRACKER:START -->", "<!-- TRACKER:END -->"


def load_rows() -> list[dict]:
    if not DATA_CSV.exists():
        return []
    with DATA_CSV.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def append_rows(day: dt.date, items: list[Item]) -> None:
    new_file = not DATA_CSV.exists()
    DATA_CSV.parent.mkdir(exist_ok=True)
    with DATA_CSV.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        for i in items:
            w.writerow({"date": day.isoformat(), "source": i.source, "title": i.title,
                        "url": i.url, "topics": ";".join(i.topics)})


def md_escape(text: str) -> str:
    return text.replace("[", "\\[").replace("]", "\\]").replace("|", "\\|")


def write_digest(day: dt.date, items: list[Item], failed: list[str]) -> Path:
    counts = Counter(t for i in items for t in i.topics)
    lines = [f"# AI Digest: {day.isoformat()}", "",
             f"**{len(items)} new items** from {len({i.source for i in items})} sources."]
    if counts:
        top = ", ".join(f"{t} ({n})" for t, n in counts.most_common(5))
        lines += ["", f"**Top topics today:** {top}"]

    by_source: dict[str, list[Item]] = {}
    for i in items:
        by_source.setdefault(i.source, []).append(i)
    for source, group in by_source.items():
        lines += ["", f"## {source}", ""]
        for i in group:
            tags = " ".join(f"`{t}`" for t in i.topics)
            lines.append(f"- [{md_escape(i.title)}]({i.url}) {tags}".rstrip())

    if failed:
        lines += ["", f"<sub>Unavailable today: {', '.join(failed)}</sub>"]
    path = DIGEST_DIR / f"{day.isoformat()}.md"
    DIGEST_DIR.mkdir(exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def trend_table(rows: list[dict], today: dt.date) -> list[str]:
    """Topic mentions per week (Monday start) for the last TREND_WEEKS weeks."""
    this_monday = today - dt.timedelta(days=today.weekday())
    weeks = [this_monday - dt.timedelta(weeks=n) for n in reversed(range(TREND_WEEKS))]
    if rows:  # hide empty weeks from before tracking began
        first = dt.date.fromisoformat(min(r["date"] for r in rows))
        weeks = [w for w in weeks if w >= first - dt.timedelta(days=first.weekday())]
    counts: dict[dt.date, Counter] = {w: Counter() for w in weeks}
    for r in rows:
        d = dt.date.fromisoformat(r["date"])
        monday = d - dt.timedelta(days=d.weekday())
        if monday in counts:
            counts[monday].update(t for t in r["topics"].split(";") if t)

    header = "| Topic | " + " | ".join(w.strftime("%b %d") for w in weeks) + " | Trend |"
    sep = "|---|" + "---:|" * len(weeks) + "---|"
    out = [header, sep]
    ordered = sorted(TOPICS, key=lambda t: -sum(counts[w][t] for w in weeks))
    for topic in ordered:
        series = [counts[w][topic] for w in weeks]
        out.append(f"| {topic} | " + " | ".join(str(n) for n in series) + f" | {spark(series)} |")
    return out


def spark(series: list[int]) -> str:
    bars = "▁▂▃▄▅▆▇█"
    hi = max(series) or 1
    return "".join(bars[round(n / hi * (len(bars) - 1))] for n in series)


def update_readme(today: dt.date) -> None:
    rows = load_rows()
    digests = sorted(DIGEST_DIR.glob("*.md"), reverse=True)
    section = [START, "", f"_Last updated: {today.isoformat()} · "
               f"{len(rows)} items tracked across {len(digests)} daily digest{'s' * (len(digests) != 1)}._", ""]
    if digests:
        section += [f"### Latest: [{digests[0].stem}](digests/{digests[0].name})", ""]
    section += ["### Topic trends (mentions per week)", ""] + trend_table(rows, today)
    section += ["", "### Recent digests", ""]
    section += [f"- [{p.stem}](digests/{p.name})" for p in digests[:RECENT_DIGESTS_IN_README]]
    section += ["", END]

    text = README.read_text(encoding="utf-8")
    before, _, rest = text.partition(START)
    _, _, after = rest.partition(END)
    README.write_text(before + "\n".join(section) + after, encoding="utf-8")
