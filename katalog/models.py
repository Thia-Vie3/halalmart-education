from django.db import models

class Produk(models.Model):
    nama = models.CharField(max_length=200)
    harga = models.IntegerField()
    deskripsi = models.TextField()
    status_halal = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nama

class ShoppingList(models.Model):
    nama_produk = models.CharField(max_length=200)
    jumlah = models.IntegerField(default=1)
    sudah_dibeli = models.BooleanField(default=False)
    ditambahkan = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_produk

class Edukasi(models.Model):
    judul = models.CharField(max_length=200)
    isi = models.TextField()
    ditambahkan = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul
    
