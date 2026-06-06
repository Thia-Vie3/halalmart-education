from django.shortcuts import render, redirect
from .models import Produk, ShoppingList

def katalog(request):
    produk_list = Produk.objects.all()
    return render(request, 'katalog/katalog.html', {'produk_list': produk_list})

def shopping_list(request):
    if request.method == 'POST':
        nama_produk = request.POST.get('nama_produk')
        jumlah = request.POST.get('jumlah')
        ShoppingList.objects.create(nama_produk=nama_produk, jumlah=jumlah)
        return redirect('shopping_list')
    
    items = ShoppingList.objects.all()
    return render(request, 'katalog/shopping_list.html', {'items': items})

from django.shortcuts import render, redirect
from .models import Produk, ShoppingList, Edukasi

def katalog(request):
    produk_list = Produk.objects.all()
    return render(request, 'katalog/katalog.html', {'produk_list': produk_list})

def shopping_list(request):
    if request.method == 'POST':
        nama_produk = request.POST.get('nama_produk')
        jumlah = request.POST.get('jumlah')
        ShoppingList.objects.create(nama_produk=nama_produk, jumlah=jumlah)
        return redirect('shopping_list')
    
    items = ShoppingList.objects.all()
    return render(request, 'katalog/shopping_list.html', {'items': items})

def edukasi(request):
    artikel_list = Edukasi.objects.all()
    return render(request, 'katalog/edukasi.html', {'artikel_list': artikel_list})