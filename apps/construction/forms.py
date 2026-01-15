from django import forms

from .models import ProgressUpdate


class ProgressUpdateForm(forms.ModelForm):
    class Meta:
        model = ProgressUpdate
        fields = ["percent", "note", "image"]

    def clean_percent(self):
        percent = self.cleaned_data.get("percent")
        if percent is None:
            return percent
        if percent > 100:
            raise forms.ValidationError("เปอร์เซ็นต์ต้องไม่เกิน 100")
        return percent
