from django import forms

from .models import HouseDesign


class HouseDesignForm(forms.ModelForm):
    class Meta:
        model = HouseDesign
        fields = ["name", "description", "cover", "floor_plan"]
