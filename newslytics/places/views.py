from django.views import generic

from .models import Place


class ListView(generic.ListView):
    model = Place
    paginate_by = 50
    ordering = ['name', 'pk']


class DetailView(generic.DetailView):
    model = Place
