from django import forms
from .models import Mark

class MarksForm(forms.ModelForm):

    class Meta:
        model = Mark
        fields = ['student','subject','exam','score']