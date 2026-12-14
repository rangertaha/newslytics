# newslytics

newslytics is a Django project for crawling news sites and analyzing what they
publish. It discovers RSS feeds, downloads and parses articles with
[newspaper4k](https://github.com/AndyTheFactory/newspaper4k), extracts authors
and language, scores sentiment with VADER, and gives you a small web UI plus
the Django admin over all of it.

```bash
pip install newslytics
```

```{toctree}
:maxdepth: 2

install
usage
configuration
api
changelog
```
