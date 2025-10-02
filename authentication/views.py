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
