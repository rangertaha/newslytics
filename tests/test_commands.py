import io

import pytest
from django.core.management import call_command

from newslytics.crawling.models import Crawl
from newslytics.domains.models import Domain
from newslytics.news.models import Feed

from .fakes import FakeSource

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
