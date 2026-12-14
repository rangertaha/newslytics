from django.views import generic

from .models import Domain


class ListView(generic.ListView):
    model = Domain
    paginate_by = 50
    ordering = ['domain', 'suffix', 'sub', 'pk']


class DetailView(generic.DetailView):
    model = Domain
