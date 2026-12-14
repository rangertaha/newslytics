# Newslytics

[![CI](https://github.com/rangertaha/newslytics/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/newslytics/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/newslytics/coverage.json)](https://github.com/rangertaha/newslytics/actions/workflows/pages.yml)
[![PyPI](https://img.shields.io/pypi/v/newslytics)](https://pypi.org/project/newslytics/)
[![Python](https://img.shields.io/pypi/pyversions/newslytics)](https://pypi.org/project/newslytics/)
[![Docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://rangertaha.github.io/newslytics/)
[![Docker](https://img.shields.io/docker/v/rangertaha/newslytics?label=docker&sort=semver)](https://hub.docker.com/r/rangertaha/newslytics)
[![License](https://img.shields.io/github/license/rangertaha/newslytics)](https://github.com/rangertaha/newslytics/blob/master/LICENSE)

A Django project for crawling news sites and analyzing what they publish.

It discovers RSS feeds, downloads and parses articles with
[newspaper4k](https://github.com/AndyTheFactory/newspaper4k), extracts authors
and language, scores sentiment with VADER, and gives you a small web UI plus
the Django admin over all of it.

* Load news-site domains from a text file
* Find the RSS and Atom feeds on each domain
* Fetch articles from the feeds or by crawling the domains
* Score article sentiment
* Browse articles, domains, people and crawl history

Docs: https://rangertaha.github.io/newslytics/

## Requirements

* Python 3.12+
* [PostgreSQL](https://www.postgresql.org/) (several models use `ArrayField`)

## Installation

```bash
pip install newslytics
```

This installs a `newslytics` command that runs the Django management commands
(`manage.py` does the same in a checkout). Create the tables and an admin
user, then start the server:

```bash
export POSTGRES_HOST=localhost POSTGRES_USER=newslytics POSTGRES_PASSWORD=newslytics
newslytics migrate
newslytics createsuperuser
newslytics runserver    # http://127.0.0.1:8000/
```

Article summaries need NLTK's punkt data:

```bash
python -m nltk.downloader punkt punkt_tab
```

## Docker

The image runs gunicorn on port 8000 with `DJANGO_DEBUG=0`. Uploaded images go
in the `/data` volume; with debug off Django doesn't serve them, so put a web
server in front for `/media/`:

```bash
docker run --rm -p 8000:8000 \
  -e DJANGO_SECRET_KEY=change-me -e DJANGO_ALLOWED_HOSTS=localhost \
  -e POSTGRES_HOST=db.example.com -v newslytics:/data \
  rangertaha/newslytics
```

Any command runs in the same image, for example
`docker run --rm -e POSTGRES_HOST=db.example.com rangertaha/newslytics newslytics migrate`.

## Usage

Seed domains from a file with one URL per line
([data/](https://github.com/rangertaha/newslytics/tree/master/data) has sample lists):

```bash
newslytics load_domains domains.txt
```

Find the feeds on each new domain, then fetch their articles:

```bash
newslytics crawl_feeds
newslytics get_feed_items
```

Or crawl the domains for articles directly, and score sentiment:

```bash
newslytics crawl_articles    # domains not yet marked valid
newslytics crawl_domains     # domains already marked valid
newslytics sentiment
```

Other commands: `clean_domains` (follow redirects for a list of bare site
names and save them), `export_domains` and `export_feeds` (print URLs).

## Configuration

Settings come from environment variables:

* `DJANGO_SECRET_KEY`: set a real one in production
* `DJANGO_DEBUG`: defaults to `True`, set `0` in production
* `DJANGO_ALLOWED_HOSTS`: comma-separated, required when debug is off
* `DJANGO_STATIC_ROOT`, `DJANGO_MEDIA_ROOT`: default to `static` and `media` in the working directory
* `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`: default to `newslytics`
* `POSTGRES_HOST`, `POSTGRES_PORT`: default to `localhost` and the driver's port

## Development

With [uv](https://docs.astral.sh/uv/) and Docker:

```bash
make db        # Postgres in Docker
make install   # uv sync into .venv
make test      # pytest with coverage
make lint      # ruff
make docs      # Sphinx
```

## TODO

* `rank` and `create_crawling_groups` are stubs
* Replace the Satori live streams (`live_news`, `live_rss`) with another source

## License

[MIT](https://github.com/rangertaha/newslytics/blob/master/LICENSE)
