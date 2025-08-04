from django import forms
from .models import Publication, Chapter, Section

class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = ['title', 'code', 'year', 'description']

class ChapterForm(forms.ModelForm):
    class Meta:
        model = Chapter
        fields = ['publication', 'number', 'title']


class SectionForm(forms.ModelForm):
    class Meta:
        model = Section
        fields = ['chapter', 'parent', 'number', 'title', 'current_content']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if 'chapter' in self.data:
            try:
                chapter_id = int(self.data.get('chapter'))
                self.fields['parent'].queryset = Section.objects.filter(chapter_id=chapter_id)
            except (ValueError, TypeError):
                self.fields['parent'].queryset = Section.objects.none()
        elif self.instance.pk:
            self.fields['parent'].queryset = Section.objects.filter(chapter=self.instance.chapter)
        else:
            self.fields['parent'].queryset = Section.objects.none()
