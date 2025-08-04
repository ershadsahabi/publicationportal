from django.views.generic import CreateView, UpdateView
from .forms import SectionEditProposalForm
from publications.models import Section
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.contrib.auth.mixins import UserPassesTestMixin
from django.views.generic.detail import DetailView
from django.views.generic.edit import FormMixin
from .models import SectionEditProposal, ProposalComment
from .forms import ProposalCommentForm
from django.forms import formset_factory
from references.forms import ProposalReferenceForm
from references.models import ProposalReference
from publications.models import Section
from django.db.models import Count, Q
from django.views.generic import UpdateView
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from publications.models import SectionLock
from .forms import ProposalReviewForm 
from django.contrib.auth.decorators import login_required, user_passes_test


class SectionEditProposalCreateView(CreateView):
    model = SectionEditProposal
    form_class = SectionEditProposalForm
    template_name = 'proposals/propose_edit.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ReferenceFormSet = formset_factory(ProposalReferenceForm, extra=1)
        if self.request.method == 'POST':
            context['reference_formset'] = ReferenceFormSet(self.request.POST)
        else:
            context['reference_formset'] = ReferenceFormSet()

    
        # اضافه کردن section به context
        section = get_object_or_404(Section, pk=self.kwargs['section_id'])
        context['section'] = section

        return context


    def form_valid(self, form):
        section = get_object_or_404(Section, pk=self.kwargs['section_id'])
        form.instance.section = section
        form.instance.proposed_by = self.request.user
        self.object = form.save()

        ReferenceFormSet = formset_factory(ProposalReferenceForm, extra=3)
        formset = ReferenceFormSet(self.request.POST)

        if formset.is_valid():
            for rf in formset:
                cd = rf.cleaned_data
                if cd.get('reference'):
                    ProposalReference.objects.create(
                        proposal=self.object,
                        reference=cd['reference'],
                        note=cd.get('note', '')
                    )

        return super().form_valid(form)

    def get_success_url(self):
        return reverse('section_detail', args=[self.kwargs['section_id']])



@user_passes_test(lambda u: u.is_staff)
@login_required
def start_review(request, pk):
    proposal = get_object_or_404(SectionEditProposal, pk=pk)

    if not proposal.is_review_in_progress:
        proposal.is_review_in_progress = True
        proposal.save()

        if not hasattr(proposal.section, 'lock'):
            SectionLock.objects.create(section=proposal.section, locked_by=request.user)

    return redirect('review_proposal', pk=pk)



@login_required
def toggle_section_lock(request, pk):
    section = get_object_or_404(Section, pk=pk)
    lock = getattr(section, 'lock', None)

    if lock:
        if lock.locked_by == request.user:
            lock.delete()
    else:
        SectionLock.objects.create(section=section, locked_by=request.user)

    proposal = section.proposals.filter(is_reviewed=False).first()
    if proposal:
        return redirect('review_proposal', pk=proposal.pk)
    else:
        return redirect('admin_dashboard')  # یا هر صفحه‌ی مناسب دیگر


class ProposalReviewView(UpdateView):
    model = SectionEditProposal
    form_class = ProposalReviewForm
    template_name = 'proposals/review_proposal.html'

    def dispatch(self, request, *args, **kwargs):
        self.proposal = self.get_object()

        if not self.proposal.is_review_in_progress:
            return redirect('admin_dashboard')

        section = self.proposal.section

        if not hasattr(section, 'lock'):
            SectionLock.objects.create(section=section, locked_by=request.user)
        elif section.lock.locked_by != request.user:
            return redirect('admin_dashboard')

        return super().dispatch(request, *args, **kwargs)

    def get_initial(self):
        return {
            'edited_content': self.proposal.proposed_content,
            'review_comment': self.proposal.review_comment,
        }

    def form_valid(self, form):
        proposal = form.instance
        proposal.reviewed_by = self.request.user
        proposal.is_reviewed = True

        action = form.cleaned_data['action']
        edited_content = form.cleaned_data['edited_content']

        if action == 'approve_as_is':
            proposal.section.current_content = proposal.proposed_content
            proposal.is_approved = True

        elif action == 'approve_with_changes':
            proposal.section.current_content = edited_content
            proposal.is_approved = True

        elif action == 'reject':
            proposal.is_approved = False

        proposal.section.save()
        proposal.save()

        # حذف قفل و بستن بررسی
        SectionLock.objects.filter(section=proposal.section).delete()
        proposal.is_review_in_progress = False
        proposal.save()

        return redirect(self.get_success_url())

    def get_success_url(self):
        return reverse('admin_dashboard')




class MyProposalsListView(LoginRequiredMixin, ListView):
    model = SectionEditProposal
    template_name = 'proposals/my_proposals.html'
    context_object_name = 'proposals'

    def get_queryset(self):
        return SectionEditProposal.objects.filter(proposed_by=self.request.user).order_by('-created_at')




class AdminProposalDashboardView(UserPassesTestMixin, ListView):
    model = SectionEditProposal
    template_name = 'proposals/admin_dashboard.html'
    context_object_name = 'proposals'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

    def get_queryset(self):
        status = self.request.GET.get('status')
        qs = SectionEditProposal.objects.select_related('section', 'proposed_by').order_by('-created_at')
        
        if status == 'pending':
            qs = qs.filter(is_reviewed=False)
        elif status == 'approved':
            qs = qs.filter(is_reviewed=True, is_approved=True)
        elif status == 'rejected':
            qs = qs.filter(is_reviewed=True, is_approved=False)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_status'] = self.request.GET.get('status', 'all')

        context['counts'] = {
            'all': SectionEditProposal.objects.count(),
            'pending': SectionEditProposal.objects.filter(is_reviewed=False).count(),
            'approved': SectionEditProposal.objects.filter(is_reviewed=True, is_approved=True).count(),
            'rejected': SectionEditProposal.objects.filter(is_reviewed=True, is_approved=False).count(),
        }
        return context



class ProposalDetailView(FormMixin, DetailView):
    model = SectionEditProposal
    template_name = 'proposals/proposal_detail.html'
    form_class = ProposalCommentForm

    def get_success_url(self):
        return self.request.path

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            comment = form.save(commit=False)
            comment.proposal = self.object
            comment.user = request.user
            comment.save()
            return self.form_valid(form)
        return self.form_invalid(form)




class ProposalListView(ListView):
    model = SectionEditProposal
    template_name = 'proposals/proposal_list.html'
    context_object_name = 'proposals'
    ordering = ['-created_at']
