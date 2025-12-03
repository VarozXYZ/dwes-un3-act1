from django import forms
from django.forms import widgets

from freddyapp.models import Animatronic


class AnimatronicForm(forms.ModelForm):
    class Meta:
        model = Animatronic
        fields ="__all__"
        labels = {
            "name": "Name",
            "animal": "Animal type",
            "build_date": "Build date",
            "decommissioned": "Decommissioned",
            "parties": "Parties",
        }
        widgets = {
            "build_date": forms.DateInput(attrs={"type":"date"}),
            "parties": forms.CheckboxSelectMultiple()
        }
        error_messages = {
            "name": {
                "max_length": "The name of the animatronic must not be more than 50 characters long",
                "required": "The name of the animatronic is required"
            },
            "build_date": {
                "required": "The build date is required"
            },
            "animal": {
                "required": "The animal type is required"
            },
            "decommissioned": {
                "required": "The decommissioned field is required"
            }
        }
    
    # Override decommissioned to make it required (BooleanField defaults to required=False)
    decommissioned = forms.BooleanField(required=True, label="Decommissioned")