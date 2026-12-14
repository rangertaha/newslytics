import time
from datetime import UTC, datetime

from newslytics.news.management.commands.get_feed_items import Command


def test_published_is_aware_utc():
    published = time.strptime('2026-03-01 12:30:00', '%Y-%m-%d %H:%M:%S')
    result = Command()._published(published)
    assert result == datetime(2026, 3, 1, 12, 30, tzinfo=UTC)
    assert result.tzinfo is UTC


def test_published_missing():
    assert Command()._published(None) is None
