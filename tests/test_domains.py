import io

import pytest
from django.core.management import call_command

from newslytics.domains.models import Domain


@pytest.mark.parametrize(
    ('sub', 'expected'),
    [('www', 'www.example.co.uk'), ('', 'example.co.uk'), (None, 'example.co.uk')],
)
def test_str_skips_missing_subdomain(sub, expected):
    domain = Domain(sub=sub, domain='example', suffix='co.uk')
    assert str(domain) == expected


@pytest.mark.django_db
def test_export_domains():
    Domain.objects.create(proto='http', sub='www', domain='example', suffix='com')
    Domain.objects.create(proto=None, sub='', domain='news', suffix='org')
    out = io.StringIO()
    call_command('export_domains', stdout=out)
    assert sorted(out.getvalue().split()) == ['http://www.example.com', 'https://news.org']
