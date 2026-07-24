from django import forms

from .models import Flower  

class ProductForm(forms.ModelForm):

    class Meta:

        model=Flower

        exclude=['active_status','uuid']

        widgets={

            'name':forms.TextInput(attrs={'class':'form-control'}),

            'description':forms.Textarea(attrs={'class':'form-control','rows':3}),

            'photo':forms.FileInput(attrs={'class':'form-control'}),

            'category':forms.Select(attrs={'class':'form-select'}),

            'flower_type':forms.Select(attrs={'class':'form-select'}),

            'color':forms.Select(attrs={'class':'form-select'}),

            'is_available':forms.RadioSelect(attrs={'class':'form-check-input border border-5'},choices=[(True,'Available'),(False,'Not Available')]),

            'price':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter price in ₹'}),

        }