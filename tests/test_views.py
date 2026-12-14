from django.test import TestCase
from django.urls import reverse

from newslytics.crawling.models import Crawl
from newslytics.domains.models import Domain
from newslytics.news.models import Article, Feed
from newslytics.objects.models import Thing
from newslytics.people.models import Person, SocialAccount
from newslytics.places.models import Place
from newslytics.streams.models import Channel


class ListPageSmokeTests(TestCase):
    list_routes = [
        'crawling:list',
        'domains:list',
        'news:list',
        'objects:list',
        'people:list',
        'places:list',
        'streams:list',
    ]

    def test_root_redirects_to_news(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('news:list'))

    def test_list_pages_render(self):
        for route in self.list_routes:
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)


class AdminBrandingTests(TestCase):
    def test_login_page_title(self):
        response = self.client.get(reverse('admin:login'))
        self.assertContains(response, '<title>Log in | Newslytics</title>', html=True)
        self.assertContains(response, 'Newslytics Administration')


class DetailPageTests(TestCase):
    def test_detail_pages_render(self):
        domain = Domain.objects.create(
            sub='www', domain='example', suffix='com', url='https://www.example.com'
        )
        Feed.objects.create(domain=domain, url='https://www.example.com/rss')
        person = Person.objects.create(first='Jane', last='Doe')
        SocialAccount.objects.create(person=person, type='twitter', url='https://x.com/jane')
        article = Article.objects.create(url='https://www.example.com/a', title='Jane Story')
        article.authors.add(person)

        pages = [
            (reverse('domains:detail', args=[domain.pk]), 'https://www.example.com/rss'),
            (reverse('people:detail', args=[person.pk]), 'Jane Story'),
            (Place.objects.create(name='Lisbon').get_absolute_url(), 'Lisbon'),
            (
                reverse('objects:detail', args=[Thing.objects.create(title='Widget').pk]),
                'Widget',
            ),
            (
                reverse(
                    'crawling:detail',
                    args=[Crawl.objects.create(domain=domain, error='timed out').pk],
                ),
                'timed out',
            ),
            (
                reverse('streams:detail', args=[Channel.objects.create(name='wire').pk]),
                'wire',
            ),
        ]
        for url, text in pages:
            with self.subTest(url=url):
                self.assertContains(self.client.get(url), text)
