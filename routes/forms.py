from django import forms
from .models import Airport

class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['code', 'parent', 'position', 'distance']


class SearchForm(forms.Form):
    code = forms.CharField(max_length=2)


class ShortestPathForm(forms.Form):
    source = forms.CharField(max_length=2)
    destination = forms.CharField(max_length=2)