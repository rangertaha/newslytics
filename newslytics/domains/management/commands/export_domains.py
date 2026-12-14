from django.core.management.base import BaseCommand

from newslytics.domains.models import Domain


class Command(BaseCommand):
    help = 'Output domain urls'

    def handle(self, *args, **options):
        for domain in Domain.objects.all():
            self.stdout.write(f'{domain.proto or "https"}://{domain.hostname()}')
