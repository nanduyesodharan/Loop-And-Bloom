from django import forms

from re import fullmatch

from .models import Profile

class LoginForm(forms.Form):

    email=forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-control','required':'required'}))

    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','required':'required'}))

    def clean(self):

        email=super().clean().get('email')

        _,domain=email.split('@')

        domain_list = [
                        'gmail.com',
                        'yahoo.com',
                        'mailinator.com'
                       ]
        
        if domain not in domain_list:

            self.add_error('email','Invalid email Domain')
            
        return super().clean()
    
class RegisterForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = ['first_name','last_name','email']

        widgets = {


            'first_name':forms.TextInput(attrs={'class':'form-control'}),

            'last_name':forms.TextInput(attrs={'class':'form-control'}),

            'email':forms.EmailInput(attrs={'class':'form-control'})

        }

    def clean(self):

        email=super().clean().get('email')

        _,domain=email.split('@')

        domain_list = [
                        'gmail.com',
                        'yahoo.com',
                        'mailinator.com'
                       ]
        
        if domain not in domain_list:

            self.add_error('email','Invalid email Domain')

        if Profile.objects.filter(username=email).exists():

            self.add_error('email','this email already taken')
            
        return super().clean()

class AddPhoneForm(forms.Form):

    phone=forms.CharField(max_length=14,widget=forms.TextInput(attrs={'class':'form-control'}))

    def clean(self):

        cleaned_data=super().clean()

        phone=cleaned_data.get('phone')

        pattern='(\\+?91)?\\s?[6-9]\\d{9}'

        valid=fullmatch(pattern,phone)

        if not valid:

            self.add_error('phone','Invalid Phone Number')

        if Profile.objects.filter(phone=phone).exists():

            self.add_error('phone','This Phone Number is already registered')

class OTPForm(forms.Form):

    otp=forms.CharField(max_length=4,widget=forms.TextInput(attrs={'class':'form-control'}))

class PasswordOTPForm(forms.Form):

    otp=forms.CharField(max_length=4,widget=forms.TextInput(attrs={'class':'form-control'}))


class ChangePasswordForm(forms.Form):

    new_password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))

    confirm_password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))

    def clean(self):

        cleaned_data=super().clean()

        new_password=cleaned_data.get('new_password')

        confirm_password=cleaned_data.get('confirm_password')

        if new_password != confirm_password:

            self.add_error('confirm_password','passwords Does not match')