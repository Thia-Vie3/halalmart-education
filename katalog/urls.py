from django.urls import path
from . import views

urlpatterns = [
    path('', views.katalog, name='katalog'),
    path('shopping-list/', views.shopping_list, name='shopping_list'),
    path('edukasi/', views.edukasi, name='edukasi'),
]