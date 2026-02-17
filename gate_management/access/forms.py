from django import forms
from .models import VisitLog

class EntryForm(forms.ModelForm):
    class Meta:
        model = VisitLog
        fields = ['person', 'gate', 'purpose']
        widgets = {
            'purpose': forms.Textarea(attrs={'rows': 2, 'cols': 30}),
        }

