# Hafta 05 - Fonksiyonlar, Hata Yonetimi ve Moduller

Bu hafta fonksiyonlar, parametreler, `return`, recursion, lambda, hata yonetimi ve temel moduller anlatilir.

## 1. Fonksiyonlara Giris

Fonksiyonlar tekrar eden kodlari tek yerde toplamak icin kullanilir.

```python
def merhaba_de():
    print("Merhaba")

merhaba_de()
```

Parametre alan fonksiyon:

```python
def kisi_tanit(ad, yas):
    print(f"{ad} {yas} yasindadir.")

kisi_tanit("Zeynep", 22)
```

## 2. Parametreler ve Argumanlar

Varsayilan parametre:

```python
def selamla(ad, soyad="Bilinmiyor"):
    print(ad, soyad)
```

`*args`, fazladan konumsal degerleri toplar.

```python
def yazdir(*etiketler):
    print(etiketler)
```

`**kwargs`, fazladan anahtar-deger bilgilerini toplar.

```python
def profil(**bilgiler):
    print(bilgiler)
```

Birlikte kullanim:

```python
def profil_olustur(ad, soyad="Bilinmiyor", *etiketler, sehir=None, **ek_bilgiler):
    print(ad, soyad, etiketler, sehir, ek_bilgiler)
```

## 3. return

`return`, fonksiyonun sonuc dondurmesini saglar.

```python
def kdv_hesapla(fiyat):
    return fiyat * 1.20

sonuc = kdv_hesapla(100)
```

## 4. pass, Recursion ve Lambda

`pass`, fonksiyonu gecici olarak bos birakmak icin kullanilir.

```python
def daha_sonra_yazilacak():
    pass
```

Recursion, fonksiyonun kendini cagirmasidir.

```python
def faktoriyel(sayi):
    if sayi <= 1:
        return 1
    return sayi * faktoriyel(sayi - 1)
```

Lambda, kisa fonksiyon yazimidir.

```python
karesini_al = lambda x: x * x
print(karesini_al(6))
```

## 5. Hata Yonetimi

Hata olabilecek kod `try` icine yazilir. Hata olursa `except` calisir.

```python
try:
    sayi = int("merhaba")
except ValueError:
    print("Sayiya cevrilemedi")
```

`else`, hata yoksa calisir.

```python
try:
    sayi = int("42")
except ValueError:
    print("Hata")
else:
    print("Basarili")
```

`finally`, hata olsa da olmasa da calisir.

```python
try:
    sonuc = 10 / 2
finally:
    print("Islem tamamlandi")
```

## 6. raise ve Ozel Hata

`raise`, bilincli olarak hata olusturur.

```python
def ehliyet_kontrol(yas):
    if yas < 18:
        raise ValueError("18 yasindan kucukler ehliyet alamaz")
```

Ozel hata sinifi:

```python
class OzelKayitHatasi(Exception):
    pass
```

## 7. Sik Karsilasilan Hatalar

```text
ValueError        = deger uygun degil
TypeError         = veri tipleri uyumsuz
ZeroDivisionError = sifira bolme
IndexError        = gecersiz liste indexi
KeyError          = sozlukte olmayan anahtar
NameError         = tanimlanmamis isim
```

## 8. Moduller

Hazir araclari kullanmak icin `import` edilir.

```python
import math
import random
import datetime
import time
```

Ornekler:

```python
math.sqrt(25)
math.factorial(5)
random.randint(1, 6)
datetime.datetime.now()
time.time()
```

Tarih formatlama:

```python
su_an = datetime.datetime.now()
print(su_an.strftime("%d/%m/%Y"))
```

## Kisa Ozet

```text
def             = fonksiyon tanimlar
return          = sonuc dondurur
*args           = fazladan sirali argumanlar
**kwargs        = fazladan anahtar-deger argumanlar
lambda          = kisa fonksiyon
recursion       = fonksiyonun kendini cagirmasi
try/except      = hata yakalama
else            = hata yoksa calisir
finally         = her durumda calisir
raise           = bilerek hata olusturur
import          = modul ekler
```

