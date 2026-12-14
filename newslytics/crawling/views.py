from django.views import generic

from .models import Crawl


class ListView(generic.ListView):
    model = Crawl
    paginate_by = 50
    ordering = ['-created', '-pk']


class DetailView(generic.DetailView):
    model = Crawl
