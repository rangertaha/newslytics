import io

import pytest
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from newslytics.domains.models import Domain
from newslytics.news import crawl
from newslytics.news.models import Article

from .fakes import FakeArticle, FakeSource

pytestmark = pytest.mark.django_db


@pytest.fixture
def domain():
    return Domain.objects.create(domain='example', suffix='com', url='https://example.com')


def build_returning(source):
    def build(url, memoize_articles):
        return source

    return build


def test_failed_article_does_not_stop_the_crawl(monkeypatch, domain):
    source = FakeSource(
        [
            FakeArticle('https://example.com/broken', fail=True),
            FakeArticle('https://example.com/ok', 'Good Story'),
        ]
    )
    monkeypatch.setattr(crawl.newspaper, 'build', build_returning(source))
    out, err = io.StringIO(), io.StringIO()

    result = crawl.crawl_domain(domain, memoize=False, stdout=out, stderr=err)

    assert result.error is None
    assert result.count == 1
    assert list(Article.objects.values_list('url', flat=True)) == ['https://example.com/ok']
    assert err.getvalue().startswith('https://example.com/broken: ')
    assert 'Good Story' in out.getvalue()
    assert domain.writers.get().first == 'Jane Doe'


def test_source_error_is_stored(monkeypatch, domain):
    def build(url, memoize_articles):
        raise ConnectionError('no route to host')

    monkeypatch.setattr(crawl.newspaper, 'build', build)
    result = crawl.crawl_domain(domain, memoize=True)
    result.refresh_from_db()
    assert result.error == 'no route to host'
    assert result.count == 0


def test_articles_without_summary_are_skipped(monkeypatch, domain):
    source = FakeSource([FakeArticle(summary='')])
    monkeypatch.setattr(crawl.newspaper, 'build', build_returning(source))
    assert crawl.crawl_domain(domain, memoize=True).count == 0
    assert not Article.objects.exists()


def test_sentiment_scored_with_analyzer(monkeypatch, domain):
    source = FakeSource([FakeArticle(text='This is great news.')])
    monkeypatch.setattr(crawl.newspaper, 'build', build_returning(source))
    crawl.crawl_domain(domain, memoize=True, analyzer=SentimentIntensityAnalyzer())
    assert Article.objects.get().sentiment['compound'] > 0


def test_crawl_records_duration(monkeypatch, domain):
    monkeypatch.setattr(crawl.newspaper, 'build', build_returning(FakeSource([FakeArticle()])))
    result = crawl.crawl_domain(domain, memoize=True)
    result.refresh_from_db()
    assert result.duration is not None
