import io

import pytest
from django.core.management import CommandError, call_command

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


@pytest.mark.django_db
def test_load_domains(tmp_path):
    path = tmp_path / 'domains.txt'
    path.write_text('https://www.example.com\n\n  http://news.example.org  \n')
    call_command('load_domains', str(path))
    loaded = {(d.proto, str(d), d.url) for d in Domain.objects.all()}
    assert loaded == {
        ('https', 'www.example.com', 'https://www.example.com'),
        ('http', 'news.example.org', 'http://news.example.org'),
    }


@pytest.mark.parametrize('command', ['load_domains', 'clean_domains'])
def test_missing_file_is_an_error(tmp_path, command):
    # A mistyped path used to be skipped without a word.
    with pytest.raises(CommandError, match='missing.txt'):
        call_command(command, str(tmp_path / 'missing.txt'))


class FakeResponse:
    def __init__(self, url):
        self.url = url

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


@pytest.mark.django_db
def test_clean_domains(tmp_path, monkeypatch):
    path = tmp_path / 'sites.txt'
    path.write_text('example.com\ndead.example\n')
    timeouts = []

    def urlopen(url, timeout):
        timeouts.append(timeout)
        if 'dead' in url:
            raise OSError('connection refused')
        return FakeResponse('https://www.example.com/')

    monkeypatch.setattr(
        'newslytics.domains.management.commands.clean_domains.urllib.request.urlopen', urlopen
    )
    out, err = io.StringIO(), io.StringIO()
    call_command('clean_domains', str(path), '--delay', '0', stdout=out, stderr=err)

    domain = Domain.objects.get()
    assert (domain.proto, str(domain), domain.valid) == ('https', 'www.example.com', True)
    assert out.getvalue().splitlines() == ['https://www.example.com/']
    assert 'dead.example: connection refused' in err.getvalue()
    assert timeouts == [10, 10]
