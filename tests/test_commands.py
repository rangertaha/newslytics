import io
from datetime import UTC, datetime

import pytest
from django.core.management import call_command

from newslytics.crawling.models import Crawl
from newslytics.domains.models import Domain
from newslytics.news.models import Article, Feed

from .fakes import FakeArticle, FakeSource

pytestmark = pytest.mark.django_db


def run(name, *args):
    out, err = io.StringIO(), io.StringIO()
    call_command(name, *args, stdout=out, stderr=err)
    return out.getvalue(), err.getvalue()


def test_crawl_feeds(monkeypatch):
    domain = Domain.objects.create(domain='example', suffix='com', url='https://example.com')
    source = FakeSource(feeds=['https://example.com/rss', 'https://example.com/atom'])
    monkeypatch.setattr(
        'newslytics.news.management.commands.crawl_feeds.newspaper.build',
        lambda url, memoize_articles: source,
    )
    out, _ = run('crawl_feeds')
    assert out.splitlines() == ['https://example.com']
    assert set(Feed.objects.values_list('url', flat=True)) == set(source.feeds)
    crawl = Crawl.objects.get()
    assert crawl.count == 2
    assert crawl.duration is not None
    domain.refresh_from_db()
    assert domain.valid


def test_get_feed_items(monkeypatch):
    import feedparser

    Feed.objects.create(url='https://example.com/rss')
    Feed.objects.create(url=None)
    Feed.objects.create(url='https://example.com/old', valid=False)
    parsed = {}

    def parse(url):
        parsed[url] = True
        return feedparser.FeedParserDict(
            entries=[
                feedparser.FeedParserDict(title='no link'),
                feedparser.FeedParserDict(
                    link='https://news.example.com/story',
                    published_parsed=(2026, 3, 1, 12, 0, 0, 6, 60, 0),
                ),
                feedparser.FeedParserDict(link='https://news.example.com/broken'),
            ]
        )

    def article(url):
        return FakeArticle(url, f'Title of {url}', fail=url.endswith('broken'))

    cmd = 'newslytics.news.management.commands.get_feed_items'
    monkeypatch.setattr(f'{cmd}.feedparser.parse', parse)
    monkeypatch.setattr(f'{cmd}.newspaper.Article', article)

    out, err = run('get_feed_items')

    assert list(parsed) == ['https://example.com/rss']
    story = Article.objects.get()
    assert story.url == 'https://news.example.com/story'
    assert story.published == datetime(2026, 3, 1, 12, tzinfo=UTC)
    assert str(story.domain) == 'news.example.com'
    assert out.splitlines() == ['https://news.example.com/story']
    assert err.startswith('https://news.example.com/broken: ')
