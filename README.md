# OSINT Detective Agent

An autonomous AI agent powered by Claude that conducts OSINT investigations by combining Holehe, Sherlock, and GHunt to profile individuals from publicly available data.

## Requirements

- Python 3.8+
- [Holehe](https://github.com/megadose/holehe) — `pip install holehe`
- [Sherlock](https://github.com/sherlock-project/sherlock) — `pip install sherlock-project`
- [GHunt](https://github.com/mxrch/GHunt) — follow repo instructions
- Anthropic API key

## Setup

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
```

## Usage

```bash
python detective.py investigate john@example.com
python detective.py investigate --email john@example.com --username johndoe
```

Reports are saved to `reports/` as timestamped markdown files.

## Claude Skill

The `.claude/skills/SKILL.md` file defines this capability as a Claude Code skill. Claude will automatically apply the investigation workflow when you ask it to investigate an email or username.

## Ethics

For authorized use only: personal digital footprint review, authorized security testing, or research with ethical oversight. Never for surveillance or harassment.

---

# Narrative Scraper (SeleniumBase)

A config-driven scraper in `scraper/` built on [SeleniumBase](https://github.com/seleniumbase/SeleniumBase). It uses UC (undetected) mode to get past most bot walls, follows pagination, and flags every item that hits your watch keywords.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

SeleniumBase downloads a matching ChromeDriver on first run. Chrome or Chromium must be installed. Point to a specific browser with `CHROME_BINARY=/path/to/chrome`.

## Usage

```bash
python -m scraper.scrape                     # every enabled target
python -m scraper.scrape --only quotes_demo  # specific targets
python -m scraper.scrape --headed            # watch the browser
python -m scraper.scrape --config my.yaml    # a different config file
```

Results go to `output/scrape_<timestamp>.json` and `.csv`. Each row has its fields plus `target`, `page`, `source_url`, `keyword_hits` and `scraped_at`.

## Adding a site

Edit `scraper/targets.yaml`. For each site, give a CSS selector for the repeated item (article card, post), the fields inside it, and optionally a "next page" selector. The `news_template` entry shows the pattern. A field named `link` is used to remove duplicates. Edit the `keywords` list to change what gets flagged.

Respect each site's terms and robots.txt, and keep `delay_seconds` reasonable.
