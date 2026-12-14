import newspaper
from django.core.management.base import BaseCommand
from django.utils import timezone

from newslytics.crawling.models import Crawl
from newslytics.domains.models import Domain
from newslytics.news.models import Feed


class Command(BaseCommand):
    help = 'Get RSS feeds from news sites'

    def handle(self, *args, **options):
        for domain in Domain.objects.filter(valid=False):
            crawling = Crawl.objects.create(domain=domain, otype='feed:urls', count=0)
            started = timezone.now()
            try:
                paper = newspaper.build(domain.url, memoize_articles=True)
                for feed_url in paper.feed_urls():
                    Feed.objects.get_or_create(url=feed_url, domain=domain)
                    crawling.count += 1
                self.stdout.write(domain.url)
                domain.valid = True
                domain.save()
            except Exception as e:
                crawling.error = str(e)
                self.stderr.write(f'{domain.url}: {e}')
            crawling.duration = timezone.now() - started
            crawling.save()
