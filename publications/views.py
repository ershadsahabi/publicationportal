from django.views.generic import ListView, DetailView
from .models import Publication, Chapter, Section

class PublicationListView(ListView):
    model = Publication
    template_name = 'publications/dashboard.html'

class PublicationDetailView(DetailView):
    model = Publication
    template_name = 'publications/publication_detail.html'

class ChapterDetailView(DetailView):
    model = Chapter
    template_name = 'publications/chapter_detail.html'

class SectionDetailView(DetailView):
    model = Section
    template_name = 'publications/section_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_section_id'] = self.object.pk
        context['current_chapter_id'] = self.object.chapter.pk
        context['current_publication_id'] = self.object.chapter.publication.pk
        return context
