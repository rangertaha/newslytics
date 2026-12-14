# Usage

The crawl runs as a few management commands. Each one reads from the
database and writes back to it, so you can run them on a schedule.

## Load domains

Seed the database from a text file with one site URL per line:

```bash
newslytics load_domains domains.txt
```

The repo's `data/` folder has sample lists. `clean_domains` takes bare site
names instead (`cnn.com`), follows redirects to the final URL and saves the
result as a valid domain:

```bash
newslytics clean_domains sites.txt --timeout 10 --delay 0.5
```

## Discover feeds

Find the RSS and Atom feeds on every domain not yet marked valid:

```bash
newslytics crawl_feeds
```

Each run is recorded as a crawl, with the number of feeds found, how long it
took and any error. Domains that were crawled are marked valid.

## Fetch articles

Download the articles in every valid feed:

```bash
newslytics get_feed_items
```

Or crawl the domains themselves for articles:

```bash
newslytics crawl_articles   # domains not yet marked valid, with sentiment scores
newslytics crawl_domains    # domains already marked valid
```

Articles are keyed by URL. A re-crawl refreshes the title and text but keeps
the slug. An article that fails to download is reported and skipped.

## Score sentiment

Score every stored article with VADER:

```bash
newslytics sentiment
```

## Export

Print the stored domains or feed URLs:

```bash
newslytics export_domains
newslytics export_feeds
```

## Browse

`newslytics runserver` serves the web UI at `http://127.0.0.1:8000/` with
pages for articles, domains, people, places, things, crawls and stream
channels, and the Django admin at `/admin/`.

The `live_news` and `live_rss` commands are disabled: the Satori service they
used has shut down.
