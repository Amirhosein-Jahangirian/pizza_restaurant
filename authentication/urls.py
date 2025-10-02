# django imports
from django.urls import path

# local imports
from . import views


urlpatterns = [
    path('login', views.LoginView.as_view(), name="login"),
]