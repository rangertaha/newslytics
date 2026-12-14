"""newslytics URL Configuration

https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

admin.site.site_header = 'Newslytics Administration'
admin.site.site_title = 'Newslytics'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='news:list', permanent=False)),
    path('admin/', admin.site.urls),
    path('crawling/', include('newslytics.crawling.urls')),
    path('domains/', include('newslytics.domains.urls')),
    path('news/', include('newslytics.news.urls')),
    path('objects/', include('newslytics.objects.urls')),
    path('people/', include('newslytics.people.urls')),
    path('places/', include('newslytics.places.urls')),
    path('streams/', include('newslytics.streams.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
