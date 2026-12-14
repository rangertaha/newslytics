from django.db.models import F
from django.views import generic

from .models import Article


class ListView(generic.ListView):
    model = Article
    paginate_by = 50

    def get_queryset(self):
        return super().get_queryset().order_by(F('published').desc(nulls_last=True), '-pk')


class DetailView(generic.DetailView):
    model = Article
