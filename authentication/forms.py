# python imports
import re

# django imports
from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

# local imports
from . import models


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


class RegisterForm(forms.ModelForm):
    password2 = forms.CharField(widget=(forms.PasswordInput(attrs={'type': 'password',
                                                                   'id': 'confirmPassword',
                                                                   'placeholder': 'Confirm password',
                                                                   'required': True, })))

    class Meta:
        model = models.UserProfile
        fields = ('phone_number', 'email',
                  'first_name', 'last_name', 'password')

        widgets = {'phone_number': forms.TextInput(attrs={
            'type': 'tel',
            'id': 'phone',
            'placeholder': '0939 778 2008',
            'required': True,
        }),
            'email': forms.TextInput(attrs={
                # 'type': 'email',
                'id': 'email',
                'placeholder': 'john@example.com',
            }),
            'first_name': forms.TextInput(attrs={
                'type': 'text',
                'id': 'firstName',
                'placeholder': 'John',
                'required': True,
            }),
            'last_name': forms.TextInput(attrs={
                'type': 'text',
                'id': 'lastName',
                'placeholder': 'Doe',
                'required': True,
            }),
            'password': forms.PasswordInput(attrs={
                'type': 'password',
                'id': 'password',
                'placeholder': 'Enter password',
                'required': True,
            }),
        }

    def add_error_style(self):
        for field_name in self.errors:
            if field_name in self.fields:
                classes = self.fields[field_name].widget.attrs.get('class', '')
                self.fields[field_name].widget.attrs['class'] = classes + ' error'

    def clean(self):
        cleaned_data = super().clean()
        print(cleaned_data)
        password = cleaned_data['password']
        password2 = cleaned_data['password2']

        if password != password2:
            print(self.errors)
            self.add_error('password2', 'passwords are not the same!')

        if len(password) < 8:
            print(self.errors)
            self.add_error(
                'password', 'password must be 8 characters or more!')

        return cleaned_data

    def clean_email(self):
        email = self.cleaned_data['email']
        if not email:
            return ''
        try:
            validate_email(email)
            return email
        except ValidationError:
            raise ValidationError('invalid email')

    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        if not bool(re.fullmatch(r'09[0-9]{9}', phone_number)):
            raise ValidationError(
                'please enter a valid phone number'
            )
        return phone_number
