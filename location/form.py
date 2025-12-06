from django import forms
from .models import Locataires
class LocataireForm(forms.ModelForm):
    class Meta:
        model = Locataires
        fields = ['nom','somme']
        