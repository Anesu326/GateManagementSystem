from django import forms
from .models import VisitLog

class EntryForm(forms.ModelForm):
    class Meta:
        model = VisitLog
        fields = ['person', 'purpose']
