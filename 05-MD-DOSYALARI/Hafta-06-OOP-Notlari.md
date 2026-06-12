# Hafta 06 - Nesne Yonelimli Programlama Notlari

Bu hafta siniflar, nesneler, `self`, `__init__`, sinif/nesne degiskenleri, kalitim, `super()`, classmethod, staticmethod, gizlilik ve property anlatilir.

## 1. Moduler Yapi ve __name__

Bir Python dosyasi dogrudan calistirilabilir veya baska dosyada modul olarak kullanilabilir.

```python
print(__name__)

if __name__ == "__main__":
    print("Dosya dogrudan calisti")
```

Kullanim amaci: Bir dosya import edildiginde test kodlarinin otomatik calismasini engellemek.

## 2. Sinif ve Nesne

Sinif, nesne uretmek icin kullanilan taslaktir.

```python
class Ogrenci:
    okul = "Konya Teknik"

    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas

    def kendini_tanit(self):
        print(f"{self.ad} - {self.yas} yasinda")

ogrenci = Ogrenci("Ahmet", 19)
ogrenci.kendini_tanit()
```

## 3. self ve __init__

`self`, nesnenin kendisini temsil eder. `__init__`, nesne olusturulurken calisir.

```python
class Oyuncu:
    def __init__(self, ad):
        self.ad = ad
        self.can = 100

    def tanit(self):
        print(self.ad, self.can)
```

`self.ad`, her nesneye ozel bilgidir.

## 4. Sinif Degiskeni ve Nesne Degiskeni

```python
class Sinif:
    sayi = 10          # sinif degiskeni

    def __init__(self, ad):
        self.ad = ad   # nesne degiskeni
```

Kisa fark:

```text
Sinif degiskeni = tum nesneler icin ortak
Nesne degiskeni = sadece o nesneye ozel
```

Dikkat: Sinif icindeki list/dict/set gibi degisebilir yapilar ortak davranabilir.

```python
class Ornek:
    liste = []

a = Ornek()
b = Ornek()
a.liste.append(1)
print(b.liste) # [1]
```

Nesneye ozel liste icin `self` kullanilir.

## 5. Kalitim ve super()

Kalitim, bir sinifin baska sinifin ozelliklerini devralmasidir.

```python
class Kisi:
    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas

class Musteri(Kisi):
    def __init__(self, ad, yas, musteri_no):
        super().__init__(ad, yas)
        self.musteri_no = musteri_no
```

`super()`, ust sinifin metodunu cagirmak icin kullanilir.

## 6. Nesne Metodu, classmethod, staticmethod

```python
class OgrYonetim:
    okul_adi = "Konya Teknik"

    def __init__(self, isim):
        self.isim = isim

    def kendini_tanit(self):
        print(self.isim)

    @classmethod
    def okul_goster(cls):
        print(cls.okul_adi)

    @staticmethod
    def kare_al(sayi):
        return sayi * sayi
```

```text
Nesne metodu  = self kullanir, nesneye ozel bilgiyle calisir
classmethod   = cls kullanir, sinif bilgisiyle calisir
staticmethod  = self/cls kullanmaz, yardimci fonksiyon gibidir
```

## 7. Siniflar da Nesnedir

Python'da siniflar da tasinabilir ve kullanilabilir yapilardir.

```python
class BosKutu:
    pass

def kutu_uret():
    return BosKutu()

nesne = kutu_uret()
print(type(nesne))
```

## 8. Gizlilik ve Property

Cift alt cizgi ile baslayan alanlara disaridan direkt erisilemez.

```python
class Insan:
    def __init__(self, ad, yas):
        self.ad = ad
        self.__yas = yas

    def yasi_goster(self):
        return self.__yas

    @property
    def dogum_yili(self):
        return 2025 - self.__yas
```

Kullanim:

```python
kisi = Insan("Ahmet", 20)

print(kisi.ad)
print(kisi.yasi_goster())
print(kisi.dogum_yili)
```

`@property`, metodu degisken gibi kullanmamizi saglar.

## Kisa Ozet

```text
class               = sinif tanimlar
nesne = Sinif()     = nesne olusturur
self                = nesnenin kendisi
__init__            = ilk calisan metot
sinif degiskeni     = ortak veri
nesne degiskeni     = nesneye ozel veri
kalitim             = bir sinifin digerinden turemesi
super()             = ust sinifi cagirma
@classmethod        = sinif uzerinden calisan metot
@staticmethod       = yardimci metot
__degisken          = gizlenmis alan
@property           = metodu ozellik gibi kullanma
```

