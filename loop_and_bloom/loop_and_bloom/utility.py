import string

import random

from django.core.mail import EmailMultiAlternatives

from django.template.loader import render_to_string

from decouple import config

from products.models import Order

from twilio.rest import Client

def generate_password():

    password=''.join(random.choices(string.ascii_letters+string.digits,k=8))

    return password

def send_email(recipient,template,subject,context):

    sender = config('EMAIL_HOST_USER')

    email_obj = EmailMultiAlternatives(subject,from_email=sender,to=[recipient])

    content = render_to_string(template,context)

    email_obj.attach_alternative(content,'text/html')

    email_obj.send()

def generate_order_id():

    while True:

        order_id='LB-'+''.join(random.choices(string.digits,k=7))

        if not Order.objects.filter(order_id=order_id).exists():

            return order_id

def generate_otp():

    otp=''.join(random.choices(string.digits,k=4))

    return otp

def send_otp(phone_num,otp):

    account_sid = config('TWILIO_ACCOUNT_SID')
    auth_token = config('TWILIO_AUTH_TOKEN')
    client = Client(account_sid, auth_token)
    message = client.messages.create(
    from_=config('TWILIO_NUMBER'),
    
    # Test Phase
    to=config('MY_NUMBER'),

    # User's Phone Number
    # to=phone_num,

    body=f'OTP for Verification : {otp}'
    )