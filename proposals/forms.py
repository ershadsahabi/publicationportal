
from django import forms
from .models import SectionEditProposal, ProposalComment



class SectionEditProposalForm(forms.ModelForm):
    class Meta:
        model = SectionEditProposal
        fields = ['proposed_content']


class ProposalCommentForm(forms.ModelForm):
    class Meta:
        model = ProposalComment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'نظر خود را وارد کنید...'}),
        }



class ProposalReviewForm(forms.ModelForm):
    ACTION_CHOICES = [
        ('approve_as_is', 'تایید بدون تغییر'),
        ('approve_with_changes', 'تایید با تغییر'),
        ('reject', 'رد'),
    ]

    action = forms.ChoiceField(choices=ACTION_CHOICES, widget=forms.RadioSelect, label="نتیجه بررسی")
    edited_content = forms.CharField(
        label="محتوای نهایی (در صورت تغییر)",
        widget=forms.Textarea(attrs={'rows': 10}),
        required=False
    )

    class Meta:
        model = SectionEditProposal
        fields = ['review_comment', 'action', 'edited_content']

    def clean(self):
        cleaned_data = super().clean()
        action = cleaned_data.get('action')
        edited_content = cleaned_data.get('edited_content')

        if action == 'approve_with_changes' and not edited_content:
            self.add_error('edited_content', 'لطفاً محتوای نهایی را وارد کنید.')
