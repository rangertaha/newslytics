import time
import urllib.request

import tldextract
from django.core.management.base import BaseCommand, CommandError

from newslytics.domains.models import Domain


class Command(BaseCommand):
    help = 'Resolve site names from files to their final url, save them as valid domains'

    def add_arguments(self, parser):
        parser.add_argument('file', nargs='+', type=str)
        parser.add_argument('--timeout', type=float, default=10, help='seconds per request')
        parser.add_argument('--delay', type=float, default=0.5, help='seconds between requests')

    def handle(self, *args, **options):
        for path in options['file']:
            try:
                with open(path) as f:
                    lines = [line.strip() for line in f]
            except OSError as e:
                raise CommandError(f'{path}: {e.strerror}') from e
            for line in lines:
                if line:
                    self.clean(line, options['timeout'])
                    time.sleep(options['delay'])

    def clean(self, site, timeout):
        try:
            with urllib.request.urlopen('http://' + site, timeout=timeout) as response:
                url = response.url
        except Exception as e:
            self.stderr.write(f'{site}: {e}')
            return
        d = tldextract.extract(url)
        dobj, _ = Domain.objects.get_or_create(
            proto='https' if url.startswith('https') else 'http',
            sub=d.subdomain,
            domain=d.domain,
            suffix=d.suffix,
            url=url,
            valid=True,
        )
        self.stdout.write(self.style.SUCCESS(dobj.url))
