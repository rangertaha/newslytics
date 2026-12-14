from django.views import generic

from .models import Person


class ListView(generic.ListView):
    model = Person
    paginate_by = 50
    ordering = ['last', 'first', 'pk']


class DetailView(generic.DetailView):
    model = Person
