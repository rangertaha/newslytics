"""Stand-ins for newspaper objects, so crawl code runs without the network."""

from newspaper.article import ArticleException


class FakeArticle:
    def __init__(self, url='https://example.com/n1', title='Crawled Title', fail=False, **kw):
        self.url = url
        self.title = title
        self.summary = kw.get('summary', 'A summary.')
        self.text = kw.get('text', 'Body is good.')
        self.html = '<html><body><p>Body</p></body></html>'
        self.meta_lang = kw.get('meta_lang', 'en')
        self.publish_date = kw.get('publish_date')
        self.authors = kw.get('authors', ['Jane Doe'])
        self.fail = fail

    def download(self):
        if self.fail:
            raise ArticleException(f'download failed for {self.url}')

    def parse(self):
        pass

    def nlp(self):
        pass

    def build(self):
        self.download()


class FakeSource:
    def __init__(self, articles=(), feeds=()):
        self.articles = list(articles)
        self.feeds = list(feeds)

    def feed_urls(self):
        return self.feeds
