# references/forms.py

from django import forms
from .models import ProposalReference

class ProposalReferenceForm(forms.ModelForm):
    class Meta:
        model = ProposalReference
        fields = ['reference', 'note']
        widgets = {
            'note': forms.Textarea(attrs={'rows': 2, 'placeholder': 'یادداشت اختیاری'}),
        }
