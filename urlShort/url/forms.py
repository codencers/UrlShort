from django import forms 

class Url(forms.Form):
    url = forms.CharField(label='Enter your URL', max_length=200, widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'Enter your URL'}))