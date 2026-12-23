"""Config-driven web scraper built on SeleniumBase.

A target is either an RSS/Atom feed (`feed:` URL, no selectors needed) or a
page (`url:` plus a CSS selector for each item and the fields inside it). Results land in output/ as JSON and CSV. Items that hit any
watch keyword get flagged so you can go straight to what matters.

    python -m scraper.scrape                       # all targets in scraper/targets.yaml
    python -m scraper.scrape --only quotes_demo    # one target
    python -m scraper.scrape --headed              # watch the browser work
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

import feedparser
import yaml

ROOT = Path(__file__).resolve().parent
DEFAULT_CONFIG = ROOT / "targets.yaml"
OUTPUT_DIR = ROOT.parent / "output"


def load_config(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh) or {}
    cfg.setdefault("settings", {})
    cfg.setdefault("keywords", [])
    cfg.setdefault("targets", [])
    return cfg


def compile_keywords(words: list[str]) -> list[tuple[str, re.Pattern]]:
    return [(w, re.compile(r"\b" + re.escape(w) + r"\b", re.IGNORECASE)) for w in words]


def extract_field(item, spec: dict, base_url: str) -> str:
    """Pull one field out of an item element. spec: {selector, attr}."""
    selector = spec.get("selector")
    attr = spec.get("attr", "text")
    try:
        el = item.find_element("css selector", selector) if selector else item
    except Exception:
        return ""
    if attr == "text":
        value = el.text
    else:
        value = el.get_attribute(attr) or ""
        if attr in ("href", "src") and value:
            value = urljoin(base_url, value)
    return " ".join(value.split())


def flag(row: dict, keywords) -> str:
    # Skip URLs: a path like /world-asia-india-123 would flag every story.
    blob = " ".join(str(v) for k, v in row.items() if k != "link" and not str(v).startswith("http"))
    return ";".join(sorted({w for w, rx in keywords if rx.search(blob)}))


def stamp_row(row: dict, name: str, page: int, source: str, keywords) -> dict:
    row.update(
        target=name,
        page=page,
        source_url=source,
        keyword_hits=flag(row, keywords),
        scraped_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )
    return row


def scrape_feed(target: dict, keywords) -> list[dict]:
    """Read an RSS/Atom feed. No browser, no selectors."""
    name, url = target["name"], target["feed"]
    print(f"[{name}] reading feed {url}")
    parsed = feedparser.parse(url, agent="Mozilla/5.0 (narrative-scraper)")
    if parsed.bozo and not parsed.entries:
        raise RuntimeError(f"feed unreadable: {parsed.bozo_exception}")
    rows, seen = [], set()
    for e in parsed.entries:
        link = e.get("link", "")
        if link in seen:
            continue
        seen.add(link)
        summary = re.sub(r"<[^>]+>", " ", e.get("summary", ""))
        row = {
            "title": " ".join(e.get("title", "").split()),
            "link": link,
            "summary": " ".join(summary.split()),
            "date": e.get("published", e.get("updated", "")),
        }
        rows.append(stamp_row(row, name, 1, url, keywords))
    print(f"[{name}] {len(rows)} items")
    return rows


def scrape_target(sb, target: dict, settings: dict, keywords) -> list[dict]:
    name = target["name"]
    url = target["url"]
    item_sel = target["item"]
    fields = target["fields"]
    next_sel = target.get("next")
    max_pages = int(target.get("max_pages", settings.get("max_pages", 1)))
    delay = float(settings.get("delay_seconds", 2))

    rows: list[dict] = []
    seen: set[str] = set()
    page = 1
    print(f"[{name}] opening {url}")
    if settings.get("uc_mode", True):
        sb.uc_open_with_reconnect(url, 4)
    else:
        sb.open(url)

    while True:
        try:
            sb.wait_for_element(item_sel, timeout=int(settings.get("timeout", 15)))
        except Exception:
            print(f"[{name}] no items matched '{item_sel}' on page {page}; stopping")
            break

        current_url = sb.get_current_url()
        items = sb.find_elements(item_sel)
        new = 0
        for item in items:
            row = {k: extract_field(item, spec, current_url) for k, spec in fields.items()}
            key = row.get("link") or json.dumps(row, sort_keys=True)
            if key in seen or not any(row.values()):
                continue
            seen.add(key)
            rows.append(stamp_row(row, name, page, current_url, keywords))
            new += 1
        print(f"[{name}] page {page}: {new} items")

        if not next_sel or page >= max_pages or not sb.is_element_present(next_sel):
            break
        sb.click(next_sel)
        page += 1
        time.sleep(delay)

    return rows


def write_outputs(rows: list[dict], stamp: str) -> tuple[Path, Path]:
    OUTPUT_DIR.mkdir(exist_ok=True)
    json_path = OUTPUT_DIR / f"scrape_{stamp}.json"
    csv_path = OUTPUT_DIR / f"scrape_{stamp}.csv"
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=2)
    columns: list[str] = []
    for r in rows:
        for k in r:
            if k not in columns:
                columns.append(k)
    with open(csv_path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    return json_path, csv_path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    ap.add_argument("--only", nargs="+", help="Scrape only these target names")
    ap.add_argument("--headed", action="store_true", help="Show the browser window")
    args = ap.parse_args(argv)

    cfg = load_config(args.config)
    settings = cfg["settings"]
    keywords = compile_keywords(cfg["keywords"])
    targets = [t for t in cfg["targets"] if t.get("enabled", True)]
    if args.only:
        targets = [t for t in cfg["targets"] if t["name"] in args.only]
    if not targets:
        print("No targets to scrape.", file=sys.stderr)
        return 1

    def run(target, sb=None):
        try:
            rows = scrape_feed(target, keywords) if "feed" in target else scrape_target(sb, target, settings, keywords)
        except Exception as exc:  # one broken site must not kill the run
            print(f"[{target['name']}] FAILED: {exc}", file=sys.stderr)
            return []
        if target.get("flagged_only"):
            rows = [r for r in rows if r["keyword_hits"]]
            print(f"[{target['name']}] kept {len(rows)} keyword-flagged items")
        return rows

    all_rows: list[dict] = []
    feed_targets = [t for t in targets if "feed" in t]
    page_targets = [t for t in targets if "feed" not in t]
    for target in feed_targets:
        all_rows.extend(run(target))

    if page_targets:
        from seleniumbase import SB  # only start a browser when a page target needs one

        sb_kwargs = dict(uc=settings.get("uc_mode", True), headless=not args.headed, locale="en")
        binary = os.environ.get("CHROME_BINARY") or settings.get("chrome_binary")
        if binary:
            sb_kwargs["binary_location"] = binary
        with SB(**sb_kwargs) as sb:
            for target in page_targets:
                all_rows.extend(run(target, sb))

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path, csv_path = write_outputs(all_rows, stamp)
    all_rows.sort(key=lambda r: (not r["keyword_hits"], r["target"]))  # flagged first
    flagged = sum(1 for r in all_rows if r["keyword_hits"])
    print(f"\n{len(all_rows)} items scraped, {flagged} flagged by keywords")
    print(f"JSON: {json_path}\nCSV:  {csv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
