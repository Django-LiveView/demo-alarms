from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from liveview.realtime import liveview_path

urlpatterns = [
    path('admin/', admin.site.urls),
    liveview_path(),
    path('', include('alerts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
