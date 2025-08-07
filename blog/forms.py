from django import forms

class SearchForm(forms.Form):
    query = forms.CharField(required=False, label='Search')
    category = forms.CharField(required=False, label='Category')
