# SINIF DEGISKENI ve NESNE DEGISKENI
# class icinde yazilanlar = sinif degiskeni = tum nesneler ortaktir
# self ile yazilanlar     = nesne degiskeni = her nesneye ozeldir

class Sinif:
    sayi = 10
    yazi = "Merhaba"
    boolean = True
    demet = ("abc",)          # tuple -> degismez
    liste = [1, 2]            # list -> degisir, ortaktir
    sozluk = {"ad": "Ali"}    # dict -> degisir, ortaktir
    kume = {"Python"}         # set -> degisir, ortaktir

    def __init__(self, isim):
        self.isim = isim
        self.kisisel_liste = [100]           # sadece bu nesneye ozel
        self.kisisel_sozluk = {"yas": 20}    # sadece bu nesneye ozel
        self.kisisel_kume = {"Ogrenci"}      # sadece bu nesneye ozel


a = Sinif("Ahmet")
b = Sinif("Mehmet")

print("BASLANGIC")
print("a.sayi =", a.sayi)
print("b.sayi =", b.sayi)
print("a.liste =", a.liste)
print("b.liste =", b.liste)
print("a.sozluk =", a.sozluk)
print("b.sozluk =", b.sozluk)
print("a.kume =", a.kume)
print("b.kume =", b.kume)

print("\n1) INT, STR, BOOL, TUPLE")
Sinif.sayi = 20
Sinif.yazi = "Selam"
Sinif.boolean = False
Sinif.demet = ("xyz",)

print("a.sayi =", a.sayi)
print("b.sayi =", b.sayi)
print("a.yazi =", a.yazi)
print("b.yazi =", b.yazi)
print("a.boolean =", a.boolean)
print("b.boolean =", b.boolean)
print("a.demet =", a.demet)
print("b.demet =", b.demet)

print("\n2) LIST class icinde ise ortaktir")
a.liste.append(3)
print("a.liste =", a.liste)   # [1, 2, 3]
print("b.liste =", b.liste)   # [1, 2, 3]

print("\n3) SOZLUK class icinde ise ortaktir")
a.sozluk["yas"] = 25
print("a.sozluk =", a.sozluk)   # {'ad': 'Ali', 'yas': 25}
print("b.sozluk =", b.sozluk)   # {'ad': 'Ali', 'yas': 25}

print("\n4) KUME class icinde ise ortaktir")
a.kume.add("Yapay Zeka")
print("a.kume =", a.kume)
print("b.kume =", b.kume)

print("\n5) self ile olusan liste sadece o nesneyi etkiler")
a.kisisel_liste.append(200)
print("a.kisisel_liste =", a.kisisel_liste)   # [100, 200]
print("b.kisisel_liste =", b.kisisel_liste)   # [100]

print("\n6) self ile olusan sozluk sadece o nesneyi etkiler")
a.kisisel_sozluk["sinif"] = 12
print("a.kisisel_sozluk =", a.kisisel_sozluk)   # {'yas': 20, 'sinif': 12}
print("b.kisisel_sozluk =", b.kisisel_sozluk)   # {'yas': 20}

print("\n7) self ile olusan kume sadece o nesneyi etkiler")
a.kisisel_kume.add("Yazilim")
print("a.kisisel_kume =", a.kisisel_kume)
print("b.kisisel_kume =", b.kisisel_kume)