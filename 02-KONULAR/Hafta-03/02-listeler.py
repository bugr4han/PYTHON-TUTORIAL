# ------------------------------------------------------------
# 2) LISTELER
# ------------------------------------------------------------

# bir listeyi bir listeye eşitlersek sonraki işlemlerde 2 liste de etkilenir
# bunun için copy() methodu ya da list() methodu kullanılır.
# ya da birbirlerine eşitlerken listeAdi[:] yapılır.

print("Listeler, birden fazla veriyi sirali sekilde tutmamizi saglar.")
print("Ayrica listeler degistirilebilir yapidadir.\n")

sehirler = ["Ankara", "Konya", "Istanbul"]

print("Liste:", sehirler)
print("Ilk eleman  ->", sehirler[0])
print("Son eleman  ->", sehirler[-1])
print("Ilk iki eleman ->", sehirler[0:2])

print("\nListe uzerinde degisiklik yapalim:")

# Eleman guncelleme
sehirler[1] = "Izmir"

# Eleman ekleme
sehirler.append("Bursa")          # Sona ekler
sehirler.insert(1, "Eskisehir")   # Belirli konuma ekler
sehirler.extend(["Antalya", "Adana"])  # Birden fazla eleman ekler

print("Guncel liste:", sehirler)

print("\nListeden eleman silme:")
sehirler.remove("Izmir")   # Degere gore siler
son_eleman = sehirler.pop()  # Son elemani siler ve geri dondurur
# pop index alabilir içerisine pop(2)
print("pop() ile silinen eleman:", son_eleman)
print("Liste son hali:", sehirler)

print("\nListe uzerinde dongu:")
for sehir in sehirler:
    print("-", sehir)


print("\nListe metotlari sayesinde veriler uzerinde kolayca islem yapabiliriz.\n")

sayilar = [25, 2, 115, 11, 8, 3, 4, 3]
print("Orijinal liste:", sayilar)

# Siralama
sayilar.sort()
print("Kucukten buyuge sirali hali:", sayilar)

sayilar.sort(reverse=True)
print("Buyukten kucuge sirali hali:", sayilar)

# Arama ve sayma
print("3 sayisinin ilk indeksi:", sayilar.index(3))
print("3 sayisinin listede kac kez gectigi:", sayilar.count(3))

# Kopyalama
kopya = sayilar.copy()
sayilar[0] = 999

print("\nListeyi degistirdikten sonra:")
print("Orijinal liste:", sayilar)
print("Kopya liste   :", kopya)

# List comprehension
kareler = [x * x for x in range(6)]
ciftler = [x for x in range(10) if x % 2 == 0]

print("\nList comprehension ornekleri:")
print("Kareler ->", kareler)
print("Ciftler ->", ciftler)

print("\nNot: List comprehension, listeleri daha kisa ve pratik sekilde olusturmamizi saglar.")