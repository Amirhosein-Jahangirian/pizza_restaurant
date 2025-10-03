# django imports
from django.urls import path

# local imports
from . import views


urlpatterns = [
    path('menu/', views.MenuView.as_view(), name='menu')
]
