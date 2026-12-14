import io

import pytest
from django.core.management import call_command

from newslytics.news.models import Article

pytestmark = pytest.mark.django_db


def test_scores_articles_and_skips_missing_text():
    happy = Article.objects.create(url='https://example.com/a', title='A', text='What a great day.')
    empty = Article.objects.create(url='https://example.com/b', title='B', text=None)

    call_command('sentiment', stdout=io.StringIO())

    happy.refresh_from_db()
    empty.refresh_from_db()
    assert happy.sentiment['compound'] > 0
    assert empty.sentiment['compound'] == 0.0
