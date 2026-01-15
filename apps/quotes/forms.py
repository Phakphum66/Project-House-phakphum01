from django import forms

from .models import Quote


class QuoteRequestForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ["house_design", "notes"]
