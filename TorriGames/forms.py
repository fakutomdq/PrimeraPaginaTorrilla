from django import forms

class JuegoFormulario(forms.Form):
     Nombre = forms.CharField(max_length=50)
     Genero = forms.CharField(max_length=30)
     Lanzamiento = forms.IntegerField()
     Guia =  forms.CharField(widget=forms.Textarea)
    