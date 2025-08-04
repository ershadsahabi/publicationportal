from django.urls import path
from . import views

urlpatterns = [
    path('section/<int:section_id>/comment/', views.CommentCreateView.as_view(), name='add_comment'),
    path('my-comments/', views.MyCommentsListView.as_view(), name='my_comments'),
]
