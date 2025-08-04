from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from django.views.generic import RedirectView
from accounts.admin_urls import urlpatterns as admin_urls


urlpatterns = [
    path('admin/', admin.site.urls),
    path('padmin/', include(admin_urls)),
    path('home/', include('home.urls')),
    path('', RedirectView.as_view(url='home/', permanent=True)),
    path('accounts/', include('accounts.urls')),
    path('comments/', include('comments.urls')),
    path('proposals/', include('proposals.urls')),
    path('publications/', include('publications.urls')),

]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

