# django imports
from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login

# local imports
from . import forms
from . import models


class LoginView(View):
    def get(self, request):
        form = forms.LoginForm()
        return render(request, 'authentication/login.html', {'form': form})

    def post(self, request):
        form = forms.LoginForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone_number']
            password = form.cleaned_data['password']
            print(phone)
            print(password)
            user = authenticate(request, username=phone, password=password)
            if user:
                login(request, user)
                return redirect('/')
            return render(request, 'authentication/login.html',
                          {'form': form, 'error': "Phone number or password are incorrect"})
        return render(request, 'authentication/login.html', {'form': form})


class RegisterView(View):
    def get(self, request):
        form = forms.RegisterForm()
        return render(request, 'authentication/register.html', {'form': form})

    def post(self, request):
        form = forms.RegisterForm(request.POST)
        print(f'post: {request.POST}')
        if form.is_valid():
            phone = form.cleaned_data['phone_number']
            print(form.cleaned_data)
            if models.UserProfile.objects.filter(phone_number=phone).exists():
                return render(request, 'authentication/register.html',
                              {'form': form, 'already_exist': 'this phone number already exist!'})
            user = models.UserProfile.objects.create_user(
                phone_number=phone,
                email=form.cleaned_data['email'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                password=form.cleaned_data['password'],
            )
            login(request, user)
            user.is_active = True
            user.save()
            return render(request, 'authentication/register.html', {'form': form})
        form.add_error_style()
        return render(request, 'authentication/register.html', {'form': form})
