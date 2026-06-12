# ------------------------------------------------------------
# 6) HATA YONETIMI
# ------------------------------------------------------------

print("Programlarda bazen hatalar olusabilir.")
print("Bu hatalari kontrol altinda tutmak icin hata yonetimi kullanilir.\n")

# ------------------------------------------------------------
# TRY - EXCEPT
# ------------------------------------------------------------

print("1) try - except ornegi:")
try:
    sayi = int("merhaba")
    print("Donusum basarili:", sayi)
except ValueError:
    print("Hata: Sayiya cevrilemeyen bir ifade girildi.")

print("\nAciklama:")
print("- try blogunda hata cikabilecek kod yer alir.")
print("- except blogu, hata olusursa devreye girer.")

# ------------------------------------------------------------
# TRY - EXCEPT - FINALLY
# ------------------------------------------------------------

print("\n2) try - except - finally ornegi:")
try:
    sonuc = 10 / 2
    print("Sonuc:", sonuc)
except ZeroDivisionError:
    print("Bir sayi sifira bolunemez.")
finally:
    print("finally blogu her durumda calisir.")

print("\nAciklama:")
print("- finally blogu hata olsa da olmasa da mutlaka calisir.")

# ------------------------------------------------------------
# TRY - EXCEPT - ELSE
# ------------------------------------------------------------

print("\n3) try - except - else ornegi:")
try:
    sayi = int("42")
except ValueError:
    print("Donusum hatasi oldu.")
else:
    print("Donusum basarili:", sayi)

print("\nAciklama:")
print("- else blogu sadece hata yoksa calisir.")

# ------------------------------------------------------------
# TRY - EXCEPT - ELSE - FINALLY
# ------------------------------------------------------------

print("\n4) try - except - else - finally birlikte:")
try:
    bolunen = 20
    bolen = 4
    sonuc = bolunen / bolen
except ZeroDivisionError:
    print("Hata: Bir sayi sifira bolunemez.")
else:
    print("Islem basarili, sonuc:", sonuc)
finally:
    print("Islem tamamlandi, kaynaklar kapatildi.")

print("\nAciklama:")
print("- try: hata cikabilecek kodlar yazilir.")
print("- except: hata olursa calisir.")
print("- else: hata yoksa calisir.")
print("- finally: her durumda mutlaka calisir.")

# ------------------------------------------------------------
# RAISE
# ------------------------------------------------------------

print("\n5) raise ornegi:")

def ehliyet_kontrol(yas):
    if yas < 18:
        raise ValueError("18 yasindan kucukler ehliyet alamaz.")
    return "Ehliyet alabilir."

try:
    print(ehliyet_kontrol(16))
except ValueError as hata:
    print("Hata:", hata)

print("\nAciklama:")
print("- raise, kendi belirledigimiz bir hatayi bilerek olusturmamizi saglar.")

# ------------------------------------------------------------
# OZEL HATA SINIFI
# ------------------------------------------------------------

print("\n6) Ozel hata sinifi ornegi:")

class OzelKayitHatasi(Exception):
    pass

try:
    raise OzelKayitHatasi("Kayit sistemi icin ozel bir hata olustu.")
except OzelKayitHatasi as hata:
    print("Ozel hata yakalandi:", hata)

# ------------------------------------------------------------
# EN COK KULLANILAN GOMULU HATALAR
# ------------------------------------------------------------

print("\n7) En cok kullanilan gomulu hatalar:")

print("\nValueError ornegi:")
try:
    yas = int("on sekiz")
except ValueError:
    print("ValueError: Uygun bicimde bir sayi girilmedi.")
# ------------------------------------------------------------
print("\nTypeError ornegi:")
try:
    sonuc = "10" + 5
except TypeError:
    print("TypeError: Birbirine uyumsuz veri tipleriyle islem yapildi.")
# ------------------------------------------------------------
print("\nZeroDivisionError ornegi:")
try:
    sonuc = 10 / 0
except ZeroDivisionError:
    print("ZeroDivisionError: Bir sayi sifira bolunemez.")
# ------------------------------------------------------------
print("\nIndexError ornegi:")
try:
    sayilar = [10, 20, 30]
    print(sayilar[5])
except IndexError:
    print("IndexError: Listenin disinda bir indekse erisilmeye calisildi.")
# ------------------------------------------------------------
print("\nKeyError ornegi:")
try:
    ogrenci = {"ad": "Ayse", "yas": 20}
    print(ogrenci["sinif"])
except KeyError:
    print("KeyError: Sozlukte olmayan bir anahtara erisilmeye calisildi.")
# ------------------------------------------------------------
print("\nKisa ozet:")
print("- ValueError: Veri tipi dogru gorunse bile deger uygun degildir.")
print("- TypeError: Uyumsuz veri tipleriyle islem yapilmistir.")
print("- ZeroDivisionError: Sifira bolme yapilmistir.")
print("- IndexError: Gecersiz liste indisi kullanilmistir.")
print("- KeyError: Sozlukte olmayan anahtar istenmistir.")
print("- NameError: Tanimlanmamis bir isim kullanilmistir.")
# ------------------------------------------------------------