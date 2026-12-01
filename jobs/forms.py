from django import forms
from accounts.forms import StyledFormMixin
from .models import Job, Application


class JobForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Job
        fields = ('title', 'company', 'location', 'salary', 'job_type', 'description')


class ApplicationForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Application
        fields = ('resume', 'cover_letter')

    def clean_resume(self):
        resume = self.cleaned_data['resume']
        if not resume.name.lower().endswith('.pdf'):
            raise forms.ValidationError('Please upload a PDF file only.')
        if resume.size > 2 * 1024 * 1024:
            raise forms.ValidationError('File size must be less than 2MB.')
        return resume