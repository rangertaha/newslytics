"""Shared article-ingestion helpers used by the crawl management commands."""

import newspaper
from bs4 import BeautifulSoup
from django.utils import timezone
from langdetect import detect
from langdetect.lang_detect_exception import LangDetectException

from newslytics.crawling.models import Crawl
from newslytics.news.models import Article, Language
from newslytics.people.models import Person


def detect_language(article):
    if article.meta_lang:
        return article.meta_lang
    try:
        return detect(f'{article.title} {article.summary}')
    except LangDetectException:
        return 'und'


def save_article(domain, article, published=None, sentiment=None):
    """Create or refresh the Article row for a parsed newspaper article.

    Articles are keyed by URL; everything else (including the title, which a
    publisher may correct between crawls) is refreshed on re-crawl. The slug
    is generated once in Article.save() and kept stable after that.
    """
    title = article.title[: Article._meta.get_field('title').max_length]
    language, _ = Language.objects.get_or_create(code=detect_language(article))
    atcl, _ = Article.objects.get_or_create(
        url=article.url, defaults={'domain': domain, 'title': title}
    )
    atcl.domain = domain
    atcl.title = title
    atcl.description = article.summary
    atcl.text = article.text
    atcl.html = article.html
    atcl.published = published or article.publish_date
    atcl.language = language
    if sentiment is not None:
        atcl.sentiment = sentiment
    atcl.save()

    for author in article.authors:
        person, _ = Person.objects.get_or_create(first=author)
        atcl.authors.add(person)
    return atcl


def crawl_domain(domain, *, memoize, analyzer=None, stdout=None, stderr=None):
    """Build a newspaper source for ``domain`` and save each article on it.

    An article that fails to download or parse is reported on ``stderr`` and
    skipped; an error building the source is stored on the returned Crawl.
    """
    crawl = Crawl.objects.create(domain=domain, otype='article', count=0)
    started = timezone.now()
    try:
        paper = newspaper.build(domain.url, memoize_articles=memoize)
        for article in paper.articles:
            try:
                atcl = _crawl_article(domain, article, analyzer)
            except Exception as e:
                if stderr:
                    stderr.write(f'{article.url}: {e}')
                continue
            if atcl is not None:
                domain.writers.add(*atcl.authors.all())
                if stdout:
                    stdout.write(atcl.title)
                crawl.count += 1
    except Exception as e:
        crawl.error = str(e)
        if stderr:
            stderr.write(f'{domain.url}: {e}')
    crawl.duration = timezone.now() - started
    crawl.save()
    return crawl


def _crawl_article(domain, article, analyzer):
    article.download()
    article.html = BeautifulSoup(article.html, 'html.parser').prettify()
    article.parse()
    article.nlp()
    if not (article.summary and article.title):
        return None
    sentiment = analyzer.polarity_scores(article.text) if analyzer else None
    return save_article(domain, article, sentiment=sentiment)
