from django.urls import path
from .views import HomeRedirectView, SystemOverviewView




urlpatterns = [
    path('', HomeRedirectView.as_view(), name='home'),
    path('overview/', SystemOverviewView.as_view(), name='system_overview'),
]
