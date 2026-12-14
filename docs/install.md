# Installation

## Requirements

* Python 3.12 or later
* PostgreSQL (several models use `ArrayField`)

## From PyPI

```bash
pip install newslytics
```

This installs the `newslytics` command, which runs the Django management
commands the way `manage.py` does in a checkout.

Point it at a database (see [configuration](configuration.md)), create the
tables and an admin user, then start the development server:

```bash
export POSTGRES_HOST=localhost POSTGRES_USER=newslytics POSTGRES_PASSWORD=newslytics
newslytics migrate
newslytics createsuperuser
newslytics runserver
```

Article summaries use NLTK's punkt tokenizer. Download it once:

```bash
python -m nltk.downloader punkt punkt_tab
```

## Docker

The image runs gunicorn on port 8000 and serves static files with WhiteNoise.
Uploaded images go in the `/data` volume; Django doesn't serve them with debug
off, so put a web server in front for `/media/`. The image defaults to
`DJANGO_DEBUG=0`, so it needs a secret key and the allowed hosts:

```bash
docker run --rm -p 8000:8000 \
  -e DJANGO_SECRET_KEY=change-me \
  -e DJANGO_ALLOWED_HOSTS=localhost \
  -e POSTGRES_HOST=db.example.com \
  -v newslytics:/data \
  rangertaha/newslytics
```

Run migrations and other commands in the same image:

```bash
docker run --rm -e POSTGRES_HOST=db.example.com rangertaha/newslytics newslytics migrate
```

## From source

With [uv](https://docs.astral.sh/uv/) and Docker for the database:

```bash
git clone https://github.com/rangertaha/newslytics.git
cd newslytics
make db          # Postgres in Docker
make install     # uv sync into .venv
make nltk-data
make migrate
make run         # http://127.0.0.1:8000/
```
