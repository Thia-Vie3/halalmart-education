from django.urls import path
from . import views

urlpatterns = [
    path('', views.katalog, name='katalog'),
    path('shopping-list/', views.shopping_list, name='shopping_list'),
    path('edukasi/', views.edukasi, name='edukasi'),
    path('tambah-shopping-list/', views.tambah_shopping_list, name='tambah_shopping_list'),
    path('home/', views.home, name='home'),
    path('tambah/<int:id>/', views.tambah_jumlah, name='tambah_jumlah'),
    path('kurang/<int:id>/', views.kurang_jumlah, name='kurang_jumlah'),
    path('hapus/<int:id>/', views.hapus_item, name='hapus_item'),
    path('checkout/', views.checkout, name='checkout'),
]

