from django import forms
from .models import ExamSubmission

class ExamForm(forms.ModelForm):
    class Meta:
        model = ExamSubmission
        fields = ['full_name', 'course', 'year', 'address', 'phone_number']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
