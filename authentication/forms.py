# python imports
import re

# django imports
from django import forms
from django.core.exceptions import ValidationError


class LoginForm(forms.Form):
    phone_number = forms.CharField(widget=forms.TextInput(attrs={
        'type': 'tel',
        'id': 'phone',
        'placeholder': 'e.g 0939 778 2008',
        'required': True,
    }))
    password = forms.CharField(widget=forms.TextInput(attrs={
        'type': 'password',
        'id': 'password',
        'placeholder': 'Enter your password',
        'required': True,
    }))

    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        if not bool(re.fullmatch(r'09[0-9]{9}', phone_number)):
            raise ValidationError(
                'please enter a valid phone number'
            )
        return phone_number