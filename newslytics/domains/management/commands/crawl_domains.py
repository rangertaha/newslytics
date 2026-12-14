from django.core.management.base import BaseCommand

from newslytics.domains.models import Domain
from newslytics.news.crawl import crawl_domain


class Command(BaseCommand):
    help = 'Re-crawl domains already marked valid for articles'

    def handle(self, *args, **options):
        for domain in Domain.objects.filter(valid=True):
            crawl_domain(domain, memoize=False, stdout=self.stdout, stderr=self.stderr)
