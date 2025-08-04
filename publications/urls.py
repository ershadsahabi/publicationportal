from django.urls import path
from . import views

urlpatterns = [
    path('', views.PublicationListView.as_view(), name='dashboard'),
    path('publication/<int:pk>/', views.PublicationDetailView.as_view(), name='publication_detail'),
    path('chapter/<int:pk>/', views.ChapterDetailView.as_view(), name='chapter_detail'),
    path('section/<int:pk>/', views.SectionDetailView.as_view(), name='section_detail'),
]