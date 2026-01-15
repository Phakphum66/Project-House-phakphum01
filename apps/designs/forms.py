from django import forms

from .models import HouseDesignRequest


class HouseDesignRequestForm(forms.ModelForm):
    class Meta:
        model = HouseDesignRequest
        fields = ["name", "description", "image", "floor_plan"]
