from . import views

from django.urls import path

urlpatterns=[
            path('login/',views.LoginView.as_view(),name='login'),
            
            path('logout/',views.LogoutView.as_view(),name='logout'),

            path('register/',views.RegisterView.as_view(),name='register'),

            path('profile/',views.ProfileView.as_view(),name='profile'),

            path('add-phone/',views.AddPhoneView.as_view(),name='add-phone'),

            path('verify-otp/',views.VerifyOTPView.as_view(),name='verify-otp'),
            
            path('password-otp/',views.ChangePasswordOTPView.as_view(),name='password-otp'),

            path('change-password/',views.ChangePassWordView.as_view(),name='change-password'),
]