from django.urls import path
from . import views

urlpatterns = [
    path('section/<int:section_id>/propose/', views.SectionEditProposalCreateView.as_view(), name='propose_edit'),
    path('proposal/<int:pk>/start-review/', views.start_review, name='start_review'),
    path('section/<int:pk>/toggle-lock/', views.toggle_section_lock, name='toggle_lock'),
    path('proposal/<int:pk>/review/', views.ProposalReviewView.as_view(), name='review_proposal'),
    path('my-proposals/', views.MyProposalsListView.as_view(), name='my_proposals'),
    path('admin/dashboard/', views.AdminProposalDashboardView.as_view(), name='admin_dashboard'),
    path('', views.ProposalListView.as_view(), name='proposal_list'),
    path('<int:pk>/', views.ProposalDetailView.as_view(), name='proposal_detail'),
]
