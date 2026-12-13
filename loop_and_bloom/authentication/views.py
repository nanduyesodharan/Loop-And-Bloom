from django.shortcuts import render,redirect

from django.views import View

from .forms import LoginForm,RegisterForm,AddPhoneForm,OTPForm,ChangePasswordForm

from django.contrib.auth import authenticate,login,logout

from loop_and_bloom.utility import generate_password,send_email,send_otp,generate_otp

from django.contrib.auth.hashers import make_password

from decouple import config

import threading

from django.utils.decorators import method_decorator

from django.utils import timezone

from .custom_permissions import allowed_roles

from .models import OTP

from products.models import WishList,Cart

from django.db import transaction

from django.contrib import messages

# Create your views here.

class LoginView(View):

    template='authentication/login.html'

    form_class=LoginForm

    page='Login'

    def get(self,request,*args,**kwargs):

        form=self.form_class()

        data={'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form=self.form_class(request.POST)

        if form.is_valid():

            email = form.cleaned_data.get('email')

            password = form.cleaned_data.get('password')

            user=authenticate(username=email,password=password)

            error=None

            if user :

                login(request,user)

                messages.success(request,'You are Succefully Logged in')

                return redirect('home')
            
            error = 'invalid credentials'

        data = {'form':form,'page':self.page,'error':error}

        return render(request,self.template,context=data)
    
class LogoutView(View):

    def get(self,request,*args,**kwargs):

        logout(request)

        messages.success(request,'You are Succefully Logged out')

        return redirect('home')
    
class RegisterView(View):

    template='authentication/register.html'

    form_class=RegisterForm

    page = 'Signup'

    def get(self,request,*args,**kwargs):

        form=self.form_class

        data={'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form=self.form_class(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user=form.save(commit=False)

                email=form.cleaned_data.get('email')

                user.username=email

                user.role='User'

                password=generate_password()

                user.password=make_password(password)

                user.save()

                WishList.objects.create(user=user)

                Cart.objects.create(user=user)

            subject = 'Loop and Bloom | Login Credentials'

            recipient = email

            template = 'emails/credentials.html'

            context = {'user':user,'password':password,'login_url':(f'{config('MY_URL')}/login/')}

            # send_email(recipient,template,subject,context)

            thread=threading.Thread(target=send_email,args=(recipient,template,subject,context))

            thread.start()

            messages.success(request,'You are Succefully Signed Up')

            return redirect('login')
        
        data={'form':form,'page':self.page}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(roles=['User','Admin']),name='dispatch')
class ProfileView(View):

    template='authentication/profile.html'

    def get(self,request,*args,**kwargs):

        return render(request,self.template)
    
@method_decorator(allowed_roles(roles=['User']),name='dispatch')
class AddPhoneView(View):

    template = 'authentication/phone.html'

    form_class = AddPhoneForm

    def get(self,request,*args,**kwargs) :

        form = self.form_class()

        data = {'form':form}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs) :

        form = self.form_class(request.POST)

        if form.is_valid() :

            phone = form.cleaned_data.get('phone')

            request.session['phone']=phone

            return redirect('verify-otp')
        
        data = {'form':form}

        return render(request,self.template,context=data) 
    
@method_decorator(allowed_roles(roles=['User']),name='dispatch')
class VerifyOTPView(View):

    template='authentication/otp.html'

    form_class=OTPForm

    def get(self,request,*args,**kwargs):

        form=self.form_class()

        otp=generate_otp()

        user=request.user

        phone=request.session.get('phone')

        otp_obj,created=OTP.objects.get_or_create(profile=user)

        otp_obj.otp=otp

        otp_obj.save()

        send_otp(phone,otp)

        request.session['otp_time']=timezone.now().timestamp()

        remaining_time=300

        data={'form':form,'remaining_time':remaining_time,'phone':phone}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form=self.form_class(request.POST)

        if form.is_valid():

            user=request.user

            db_otp=user.otp.otp

            input_otp=form.cleaned_data.get('otp')

            otp_time = request.session.get('otp_time')  

            current_time = timezone.now().timestamp()

            if otp_time :

                elapsed = current_time - otp_time

                remaining_time = max(0, 300 - int(elapsed))

                if elapsed > 300 :

                    error = 'OTP expired Request a Newone'

                elif db_otp == input_otp :

                    request.session.pop('otp_time')

                    phone=request.session.get('phone')

                    user.phone=phone

                    user.phone_verified=True

                    user.save()

                    request.session.pop('phone')

                    return redirect('profile')
                
                else :

                    error = 'Invalid OTP'

        data={'form':form,'remaining_time':remaining_time,'error':error}

        return render(request,self.template,context=data)
    
@method_decorator(allowed_roles(roles=['User']),name='dispatch')
class ChangePasswordOTPView(View):

    template='authentication/password-otp.html'

    form_class=OTPForm

    def get(self,request,*args,**kwargs):

        form=self.form_class()

        otp=generate_otp()

        user=request.user

        otp_obj,created=OTP.objects.get_or_create(profile=user)

        otp_obj.email_otp=otp

        otp_obj.save()

        recipient=user.email

        template='emails/password-otp-email.html'

        subject='Loop and Bloom: OTP for Change Password'

        context={'user':f'{user.first_name} {user.last_name}','otp':otp}

        # send_email(recipient,template,subject,context)

        thread=threading.Thread(target=send_email,args=(recipient,template,subject,context))

        thread.start()

        request.session['otp_time']=timezone.now().timestamp()

        remaining_time=300

        data={'form':form,'remaining_time':remaining_time}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form=self.form_class(request.POST)

        if form.is_valid():

            user=request.user

            db_otp=user.otp.email_otp

            input_otp=form.cleaned_data.get('otp')

            otp_time = request.session.get('otp_time')  

            current_time = timezone.now().timestamp()

            if otp_time :

                elapsed = current_time - otp_time

                remaining_time = max(0, 300 - int(elapsed))

                if elapsed > 300 :

                    error = 'OTP expired Request a Newone'

                elif db_otp == input_otp :

                    request.session.pop('otp_time')

                    user.otp.email_otp_verified=True

                    user.otp.save()

                    return redirect('change-password')
                
                else :

                    error = 'Invalid OTP'

        data={'form':form,'remaining_time':remaining_time,'error':error}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(roles=['User']),name='dispatch')
class ChangePassWordView(View):

    template='authentication/change-password.html'

    form_class=ChangePasswordForm

    def get(self,request,*args,**kwargs):

        user=request.user

        if user.otp.email_otp_verified:

            form=self.form_class()

            data={'form':form}

            return render(request,self.template,context=data)
        
        else:

            return redirect('password-otp')
    
    def post(self,request,*args,**kwargs):

        form=self.form_class(request.POST)

        if form.is_valid():

            user=request.user

            password=form.cleaned_data.get('new_password')

            user.password=make_password(password)

            user.save()

            user.otp.email_otp_verified=False

            user.otp.save()

            return redirect('login')
        
        data={'form':form}

        return render(request,self.template,context=data)
    