from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),   # ⭐ THIS WAS MISSING
    path('women/', views.women, name='women'),
    path('men/', views.men, name='men'),
    path('kids/', views.kids, name='kids'),
    path('brands/', views.brands, name='brands'),
    path('offers/', views.offers, name='offers'),
]

