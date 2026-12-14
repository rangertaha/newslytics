import tldextract
from django.core.management.base import BaseCommand, CommandError

from newslytics.domains.models import Domain


class Command(BaseCommand):
    help = 'Load domains from files with one url per line'

    def add_arguments(self, parser):
        parser.add_argument('file', nargs='+', type=str)

    def handle(self, *args, **options):
        for path in options['file']:
            try:
                with open(path) as f:
                    urls = [line.strip() for line in f]
            except OSError as e:
                raise CommandError(f'{path}: {e.strerror}') from e
            for url in urls:
                if url:
                    try:
                        self.load(url)
                    except Exception as e:
                        self.stderr.write(f'{url}: {e}')

    def load(self, url):
        d = tldextract.extract(url)
        Domain.objects.get_or_create(
            proto='https' if url.startswith('https') else 'http',
            sub=d.subdomain,
            domain=d.domain,
            suffix=d.suffix,
            url=url,
        )
