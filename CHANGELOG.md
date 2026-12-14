# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-13

First release, published to PyPI and Docker Hub.

### Changed

- The apps moved from the top-level `apps` package into `newslytics`
  (`newslytics.news`, `newslytics.domains`, ...). App labels are unchanged, so
  existing databases and migrations keep working, but imports of `apps.*` need
  updating.
- Installs with `pip install newslytics`, which adds a `newslytics` command
  that runs the Django management commands (`manage.py` still works in a
  checkout).
- Requires Python 3.12 or later. Packaging moved to `pyproject.toml`
  (hatchling) with a `uv.lock`; the requirements files are gone.
- newspaper4k 0.9.6 allows lxml 6, so the lxml force-upgrade step is no longer
  needed. lxml >= 6.2.1 and lxml-html-clean >= 0.4.7 are plain dependencies.
- `STATIC_ROOT` and `MEDIA_ROOT` are relative to the working directory and can
  be set with `DJANGO_STATIC_ROOT` and `DJANGO_MEDIA_ROOT`.
- The Docker image installs from the lock file, runs as a non-root user and
  keeps media under the `/data` volume.
- List pages show 50 items per page in a stable order, newest articles first.
- `Article.url` and `Feed.url` hold up to 2000 characters, and titles are
  trimmed to 250 characters when saved.
- `crawl_domains` records article authors as domain writers, like
  `crawl_articles`.
- `clean_domains` has `--timeout` (default 10 seconds) and `--delay` options.
- Article detail pages are addressed by slug; detail pages for models without
  a slug use the primary key.
- `Article` and `Place` slugs are unique, generated once and kept stable. The
  migrations backfill and de-duplicate existing slugs first.
- `Language.code` holds up to 8 characters, for regional codes such as `zh-cn`.
- Crawls key articles by URL and refresh the title, domain and content on
  re-crawl.

### Added

- Web UI templates for every app and URL routes for `people`, `places`,
  `streams` and `crawling`. The root URL redirects to the article list.
- Test suite (pytest with pytest-django) and CI with ruff, mypy, Django checks,
  tests on Python 3.12 to 3.14 against Postgres, and pip-audit.
- Docs site built with Sphinx.
- Release workflows for PyPI and Docker Hub, CodeQL, Dependabot, and
  contributing and security docs.
- WhiteNoise for serving static files from the app process.

### Fixed

- One article that failed to download stopped the crawl for its whole domain.
- `Crawl.duration` was never set.
- `get_feed_items` stored naive publish dates, and crashed on feeds without a
  URL, entries without a link and entries without a publication date.
- The `sentiment` command crashed on articles without text.
- Domains without a subdomain showed as `None.example.com` or `.example.com`,
  and `export_domains` printed `None://` for domains without a protocol.
- Languages showed blank in the admin because only the code is set.
- The admin page title had a stray `}` and the Newslytics branding never
  showed.
- `load_domains` and `clean_domains` skipped a missing file without an error,
  and `clean_domains` could hang on a host that never answered.
- Crawls failed on article and feed URLs over 250 characters.
- Every non-admin page raised `TemplateDoesNotExist`.
- `Feed.__str__` crashed the admin when a feed had no URL.
- `Person.name()` rendered double spaces when a name part was missing.
- Language detection crashed when langdetect couldn't classify the text.
- `load_domains` and `clean_domains` stored URLs with trailing newlines.
- `SocialAccount` choice typos: `linkedlin` is now `linkedin` (with a data
  migration) and "Yik Yah" is "Yik Yak".

### Removed

- The duplicate `get_feed_items` command in the `domains` app, and the empty
  `topics`, `locations` and `live_ticker` commands.

### Security

- lxml >= 6.1.1 (PYSEC-2026-87, XXE local file read) and lxml-html-clean >=
  0.4.5 (PYSEC-2026-2614, `javascript:` URLs surviving cleaning).

[Unreleased]: https://github.com/rangertaha/newslytics/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/rangertaha/newslytics/releases/tag/v0.1.0
