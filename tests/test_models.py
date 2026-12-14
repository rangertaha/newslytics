from newslytics.crawling.models import Crawl, Group
from newslytics.domains.models import Domain
from newslytics.objects.models import Thing
from newslytics.streams.models import Channel


def test_str():
    domain = Domain(domain='example', suffix='com')
    assert str(Crawl(domain=domain)) == 'example.com'
    assert str(Group(title='Daily')) == 'Daily'
    assert str(Thing(title='Widget')) == 'Widget'
    assert str(Channel(name='wire')) == 'wire'
    assert str(Channel()) == ''
