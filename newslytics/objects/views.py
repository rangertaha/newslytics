from django.db.models import F
from django.views import generic

from .models import Thing


class ListView(generic.ListView):
    model = Thing
    paginate_by = 50

    def get_queryset(self):
        return super().get_queryset().order_by(F('created').desc(nulls_last=True), '-pk')


class DetailView(generic.DetailView):
    model = Thing
