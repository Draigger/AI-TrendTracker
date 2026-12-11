"""Entry point: python -m tracker"""

import datetime as dt
import os
import sys

from . import charts, report
from .config import GEMINI_MODEL_DEFAULT, SOURCES
from .feeds import fetch, parse, select
from .score import score
from .summarize import summarize


def collect(seen: set[str]) -> tuple[list, list[str]]:
    new_items, failed = [], []
    for src in SOURCES:
        try:
            items = parse(fetch(src["url"]), src["name"])[: src.get("window")]
        except Exception as exc:  # one broken feed must not stop the others
            print(f"[skip] {src['name']}: {exc}", file=sys.stderr)
            failed.append(src["name"])
            continue
        fresh = [i for i in items if i.url not in seen]
        picked = select(fresh, src["max_items"], src["require_topic"])
        for i in picked:
            i.score = score(i)
        seen.update(i.url for i in picked)
        new_items.extend(picked)
        print(f"[ok]   {src['name']}: {len(items)} in feed, {len(fresh)} new, {len(picked)} kept")
    return new_items, failed


def main() -> int:
    today = dt.datetime.now(dt.timezone.utc).date()
    if report.digest_path(today).exists():
        print(f"Digest for {today} already exists; nothing to do.")
        return 0

    report.ensure_schema()
    seen = {r["url"] for r in report.load_rows()}
    new_items, failed = collect(seen)
    if len(failed) == len(SOURCES):
        print("All sources failed; nothing written.", file=sys.stderr)
        return 1

    if new_items:
        summary = summarize(new_items)
        model = os.environ.get("GEMINI_MODEL", "").strip() or GEMINI_MODEL_DEFAULT
        path = report.write_digest(today, new_items, failed, summary)
        report.append_rows(today, new_items)
        report.save_latest(today, new_items, summary, model)
        print(f"Wrote {report.rel(path)} with {len(new_items)} items (summary: {summary.by})")
    else:
        print("No new items today.")

    rows = report.load_rows()
    if today.weekday() == 0:  # Monday: roll up last week
        if weekly := report.write_weekly(rows, today - dt.timedelta(days=7)):
            print(f"Wrote {report.rel(weekly)}")
    charts.write_all(rows, today, report.ASSETS)
    report.update_readme(today, rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
