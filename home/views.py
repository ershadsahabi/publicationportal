from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from publications.models import Publication, Chapter, Section
from proposals.models import SectionEditProposal
from comments.models import Comment

class HomeRedirectView(View):
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('system_overview')  # اسم URL داشبورد شما
        else:
            return redirect('login')  # صفحه ورود



class SystemOverviewView(LoginRequiredMixin, TemplateView):
    template_name = 'home/system_overview.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # آمار کلی
        context['publication_count'] = Publication.objects.count()
        context['chapter_count'] = Chapter.objects.count()
        context['section_count'] = Section.objects.count()
        context['proposal_count'] = SectionEditProposal.objects.count()
        context['comment_count'] = Comment.objects.count()

        # لیست آخرین پیشنهادات و نظرات
        context['recent_proposals'] = SectionEditProposal.objects.order_by('-created_at')[:5]
        context['recent_comments'] = Comment.objects.order_by('-created_at')[:5]

        return context

