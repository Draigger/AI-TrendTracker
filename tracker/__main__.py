"""Entry point: python -m tracker"""

import datetime as dt
import sys

from . import report
from .config import SOURCES
from .feeds import fetch, parse, select


def main() -> int:
    today = dt.datetime.now(dt.timezone.utc).date()
    if (report.DIGEST_DIR / f"{today.isoformat()}.md").exists():
        print(f"Digest for {today} already exists; nothing to do.")
        return 0
    seen = {r["url"] for r in report.load_rows()}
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
        seen.update(i.url for i in picked)
        new_items.extend(picked)
        print(f"[ok]   {src['name']}: {len(items)} in feed, {len(fresh)} new, {len(picked)} kept")

    if len(failed) == len(SOURCES):
        print("All sources failed; nothing written.", file=sys.stderr)
        return 1
    if new_items:
        path = report.write_digest(today, new_items, failed)
        report.append_rows(today, new_items)
        print(f"Wrote {path.name} with {len(new_items)} items")
    else:
        print("No new items today.")
    report.update_readme(today)
    return 0


if __name__ == "__main__":
    sys.exit(main())
