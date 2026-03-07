from django import forms
from .models import VisitLog, Person

class EntryForm(forms.ModelForm):
    class Meta:
        model = VisitLog
        fields = ['person', 'gate', 'purpose']
        widgets = {
            'purpose': forms.Textarea(attrs={'rows': 2, 'cols': 30}),
        }

class VisitorForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['first_name', 'last_name', 'phone_number']  # your visitor fields