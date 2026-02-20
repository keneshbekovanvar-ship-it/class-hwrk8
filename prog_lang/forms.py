from django import forms
from prog_lang.models import ProgLang

class ProglangForm(forms.ModelForm):
    class Mate:
        model = ProgLang
        fields = "__all__"
