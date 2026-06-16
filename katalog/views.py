from django.shortcuts import render, redirect
from .models import Produk, ShoppingList, Edukasi


def home(request):
    context = {
        'jumlah_produk': Produk.objects.count(),
        'jumlah_artikel': Edukasi.objects.count(),
        'produk_unggulan': Produk.objects.all()[:3],
        'artikel_terbaru': Edukasi.objects.all().order_by('-ditambahkan')[:3],
    }

    return render(
        request,
        'katalog/home.html',
        context
    )

def katalog(request):
    produk_list = Produk.objects.all()
    return render(request, 'katalog/katalog.html', {'produk_list': produk_list})


def shopping_list(request):
    if request.method == 'POST':
        nama_produk = request.POST.get('nama_produk')
        jumlah = request.POST.get('jumlah')

        ShoppingList.objects.create(
            nama_produk=nama_produk,
            jumlah=jumlah
        )

        return redirect('shopping_list')

    items = ShoppingList.objects.all()

    return render(
        request,
        'katalog/shopping_list.html',
        {'items': items}
    )


def edukasi(request):
    artikel_list = Edukasi.objects.all()

    return render(
        request,
        'katalog/edukasi.html',
        {'artikel_list': artikel_list}
    )


def tambah_shopping_list(request):
    if request.method == "POST":
        ShoppingList.objects.create(
            nama_produk=request.POST["nama_produk"],
            jumlah=1
        )

    return redirect('/katalog')

def tambah_jumlah(request, id):
    item = ShoppingList.objects.get(id=id)
    item.jumlah += 1
    item.save()

    return redirect('shopping_list')

def kurang_jumlah(request, id):
    item = ShoppingList.objects.get(id=id)

    if item.jumlah > 1:
        item.jumlah -= 1
        item.save()
    else:
        item.delete()

    return redirect('shopping_list')

def hapus_item(request, id):
    item = ShoppingList.objects.get(id=id)
    item.delete()

    return redirect('shopping_list')

def checkout(request):
    ShoppingList.objects.all().delete()

    return redirect('shopping_list')

