from django.core.management.base import BaseCommand

from newslytics.news.models import Feed


class Command(BaseCommand):
    help = 'Output RSS feed urls'

    def handle(self, *args, **options):
        for feed in Feed.objects.filter(valid=True):
            self.stdout.write(self.style.SUCCESS(f'{feed.url}'))
