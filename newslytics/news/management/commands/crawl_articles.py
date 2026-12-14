from django.core.management.base import BaseCommand
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from newslytics.domains.models import Domain
from newslytics.news.crawl import crawl_domain


class Command(BaseCommand):
    help = 'Crawl domains not yet marked valid for articles, with sentiment scores'

    def handle(self, *args, **options):
        analyzer = SentimentIntensityAnalyzer()
        for domain in Domain.objects.filter(valid=False):
            crawl_domain(
                domain, memoize=True, analyzer=analyzer, stdout=self.stdout, stderr=self.stderr
            )
            domain.valid = True
            domain.save()
