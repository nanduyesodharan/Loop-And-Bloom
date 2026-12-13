from django import forms

from .models import Flower,DeliveryAddress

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

            'price':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter price in ₹'}),

            'is_available':forms.RadioSelect(attrs={'class':'form-check-input border border-5'},choices=[(True,'Available'),(False,'Not Available')]),

        }

class DeliveryAddressForm(forms.ModelForm):

    class Meta:

        model = DeliveryAddress

        fields = [
            'house_num_or_building_name',
            'landmark',
            'place',
            'pincode',
        ]

        widgets = {

            'house_num_or_building_name': forms.TextInput(attrs={'class':'form-control'}),

            'landmark': forms.Textarea(attrs={'class':'form-control','rows':2}),

            'place': forms.TextInput(attrs={'class':'form-control'}),

            'pincode': forms.TextInput(attrs={'class':'form-control'}),
        }