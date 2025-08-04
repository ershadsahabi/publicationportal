# accounts/admin_urls.py

from django.urls import path
from .admin_root import admin_root

urlpatterns = [
    path('', admin_root.urls),
]
