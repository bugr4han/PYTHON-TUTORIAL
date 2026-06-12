# ------------------------------------------------------------
# 4) SELF VE __init__ METODU
# ------------------------------------------------------------

print("self, nesnenin kendi ozelliklerine erismeyi saglar.")
print("__init__ ise nesne olusturulurken ilk degerleri vermek icin kullanilir.\n")


class Oyuncu:
    can_sayisi = 3

    def __init__(self, ad):
        self.ad = ad
        self.can = 100
        gecici = "Bu bilgi sadece __init__ icinde vardir."
        print("Gecici degisken:", gecici)

    def tanit(self):
        print(f"{self.ad} | can: {self.can} | can_sayisi: {self.can_sayisi}")


oyuncu = Oyuncu("Hakan")

print("\nNesne bilgileri:")
oyuncu.tanit()



class Sinif:
    sayi = 10          # sinif degiskeni
    okul = "Python Okulu"

    def __init__(self, ad):
        self.ad = ad           # nesne degiskeni
        self.notu = 50         # nesne degiskeni

# Sinif        -> sinifin kendisi
# Sinif()      -> yeni bir nesne olusturur
# Sinif.sayi   -> sinif degiskenine sinif uzerinden erisir
# a.sayi       -> once nesnede arar, yoksa sinifa gider
# self.ad      -> her nesneye ozel degiskendir

a = Sinif("Ali")
b = Sinif("Veli")

print("1) SINIF DEGISKENLERI")
print("Sinif.sayi =", Sinif.sayi)   # 10
print("a.sayi =", a.sayi)           # 10
print("b.sayi =", b.sayi)           # 10

print("\n2) NESNE DEGISKENLERI (__init__ ile gelenler)")
print("a.ad =", a.ad)               # Ali
print("b.ad =", b.ad)               # Veli
print("a.notu =", a.notu)           # 50
print("b.notu =", b.notu)           # 50

print("\n3) Sinif().sayi")
print(Sinif('Zeynep').sayi)         # 10
# () yeni nesne olusturur
# sonra onun icinden sayi'ya bakar

print("\n4) Sinif().ad")
print(Sinif('Zeynep').ad)           # Zeynep
# __init__ calisir
# self.ad = 'Zeynep' olur

print("\n5) a.sayi degisirse sadece a nesnesi degisir")
a.sayi = 100
print("a.sayi =", a.sayi)           # 100
print("b.sayi =", b.sayi)           # 10
print("Sinif.sayi =", Sinif.sayi)   # 10

print("\n6) Sinif.sayi degisirse sinif degiskeni degisir")
Sinif.sayi = 999
print("Sinif.sayi =", Sinif.sayi)   # 999
print("b.sayi =", b.sayi)           # 999
print("Sinif('Can').sayi =", Sinif("Can").sayi)  # 999
print("a.sayi =", a.sayi)           # 100
# a nesnesinin kendi sayi degeri oldugu icin 100 kalir

print("\n7) a.notu degisirse sadece a etkilenir")
a.notu = 80
print("a.notu =", a.notu)           # 80
print("b.notu =", b.notu)           # 50

print("\n8) a.ad degisirse sadece a etkilenir")
a.ad = "Ahmet"
print("a.ad =", a.ad)               # Ahmet
print("b.ad =", b.ad)               # Veli