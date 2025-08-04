from django.views.generic.edit import CreateView
from .models import Comment
from .forms import CommentForm
from publications.models import Section
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse

class CommentCreateView(CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'comments/add_comment.html'

    def form_valid(self, form):
        section = get_object_or_404(Section, pk=self.kwargs['section_id'])
        form.instance.section = section
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('section_detail', args=[self.kwargs['section_id']])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # اضافه کردن section به context
        section = get_object_or_404(Section, pk=self.kwargs['section_id'])
        context['section'] = section

        return context

class MyCommentsListView(LoginRequiredMixin, ListView):
    model = Comment
    template_name = 'comments/my_comments.html'
    context_object_name = 'comments'

    def get_queryset(self):
        return Comment.objects.filter(user=self.request.user).order_by('-created_at')
