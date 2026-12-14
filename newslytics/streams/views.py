from django.views import generic

from .models import Channel


class ListView(generic.ListView):
    model = Channel
    paginate_by = 50
    ordering = ['name', 'pk']


class DetailView(generic.DetailView):
    model = Channel
