# Hafta 09 - NumPy Notlari

NumPy, Python'da sayisal verilerle hizli ve pratik islem yapmak icin kullanilir.
Listeye benzer; fakat matematiksel islemleri eleman eleman uygulayabildigi icin veri analizi ve bilimsel hesaplamalarda cok kullanislidir.

```python
import numpy as np
```

Bu notlarda temel olarak su dizi uzerinden dusunebiliriz:

```python
notlar = np.array([70, 85, 60, 85, 100])
```

## 1. NumPy Dizisi Olusturma

`np.array()` Python listesini NumPy dizisine cevirir.

```python
liste = [1, 2, 3]
dizi = np.array([1, 2, 3])

print(liste * 2)  # [1, 2, 3, 1, 2, 3]
print(dizi * 2)   # [2 4 6]
```

NumPy'da boyut mantigi:

```python
tek_deger = np.array(10)                 # 0 boyutlu
bir_boyut = np.array([1, 2, 3])          # 1 boyutlu
iki_boyut = np.array([[1, 2], [3, 4]])   # 2 boyutlu, tablo gibi
```

## 2. Temel Ozellikler

```python
notlar = np.array([70, 85, 60, 85, 100])

print(notlar.ndim)   # boyut sayisi: 1
print(notlar.shape)  # sekil: (5,)
print(notlar.size)   # toplam eleman sayisi: 5
print(notlar.dtype)  # veri tipi
```

Kisa anlamlari:

```text
ndim   = kac boyutlu?
shape  = kac satir/sutun veya eleman var?
size   = toplam kac eleman var?
dtype  = elemanlarin veri tipi ne?
```

## 3. Indeksleme ve Dilimleme

Indeksleme tek eleman secmek icin kullanilir.

```python
dizi = np.array([10, 20, 30, 40])

print(dizi[0])   # 10
print(dizi[-1])  # 40
```

Iki boyutlu dizilerde satir ve sutun birlikte yazilir:

```python
tablo = np.array([[10, 20, 30], [40, 50, 60]])

print(tablo[0])     # ilk satir
print(tablo[1, 2])  # 2. satir 3. sutun: 60
```

Dilimleme belli bir araligi alir. Bitis indeksi dahil edilmez.

```python
dizi = np.array([10, 20, 30, 40, 50, 60])

print(dizi[1:4])  # [20 30 40]
print(dizi[:3])   # [10 20 30]
print(dizi[3:])   # [40 50 60]
print(dizi[::2])  # [10 30 50]
```

Tabloda satir/sutun dilimleme:

```python
tablo = np.array([[10, 20, 30], [40, 50, 60]])

print(tablo[0, 1:3])  # ilk satirdan 20 ve 30
print(tablo[:, 0])    # tum satirlarin ilk sutunu
```

## 4. Veri Tipleri ve Donusum

NumPy dizisinin tipi `dtype` ile gorulur. Dizi olustururken tip verilebilir.

```python
sayilar = np.array([1, 2, 3])
ondalik = np.array([1.5, 2.5, 3.5])
metinler = np.array(["Ali", "Ayse"])

print(sayilar.dtype)
print(ondalik.dtype)
print(metinler.dtype)

yeni = np.array([1, 2, 3], dtype="float")
print(yeni)  # [1. 2. 3.]
```

Sonradan tip donusturmek icin `astype()` kullanilir.

```python
dizi = np.array([1.2, 2.8, 3.5])

tam_sayi = dizi.astype(int)
metin = dizi.astype(str)
```

## 5. Dizi Uretimi

Hazir diziler uretmek icin sik kullanilan fonksiyonlar:

```python
print(np.zeros(5))          # [0. 0. 0. 0. 0.]
print(np.ones(5))           # [1. 1. 1. 1. 1.]
print(np.full((2, 3), 7))   # 2x3 boyutunda 7'ler
print(np.arange(0, 10, 2))  # [0 2 4 6 8]
print(np.linspace(0, 10, 5)) # 0 ile 10 arasinda 5 esit nokta
```

Kisa not:

```text
arange baslangic, bitis, artis mantigi ile calisir.
Bitis degeri dahil edilmez.
linspace ise baslangic ile bitis arasini esit parcalara boler.
```

## 6. Dizi Metotlari ve Fonksiyonlari

Bu bolumde dizinin seklini degistirme, birlestirme, bolme, kopyalama, siralama ve arama gibi sik kullanilan islemler vardir.

### reshape()

`reshape()` dizinin seklini degistirir. Eleman sayisi uygun olmalidir.

```python
dizi = np.array([1, 2, 3, 4, 5, 6])

tablo = dizi.reshape(2, 3)
print(tablo)
```

Cikti:

```text
[[1 2 3]
 [4 5 6]]
```

Tekrar tek boyuta cevirmek:

```python
geri = tablo.reshape(-1)
print(geri)  # [1 2 3 4 5 6]
```

### concatenate()

`np.concatenate()` dizileri birlestirir.

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate((a, b)))  # [1 2 3 4 5 6]
```

Iki boyutlu dizilerde `axis` kullanilir.

```python
tablo1 = np.array([[1, 2], [3, 4]])
tablo2 = np.array([[5, 6], [7, 8]])

print(np.concatenate((tablo1, tablo2), axis=0))  # alt alta
print(np.concatenate((tablo1, tablo2), axis=1))  # yan yana
```

### array_split()

`np.array_split()` diziyi parcalara ayirir.

```python
dizi = np.array([1, 2, 3, 4, 5, 6])

parcalar = np.array_split(dizi, 3)
print(parcalar[0])  # [1 2]
print(parcalar[1])  # [3 4]
print(parcalar[2])  # [5 6]
```

### copy() ve view()

`copy()` bagimsiz kopya olusturur; asil dizi etkilenmez.

```python
dizi = np.array([10, 20, 30])

kopya = dizi.copy()
kopya[0] = 999

print(dizi)   # [10 20 30]
print(kopya)  # [999  20  30]
```

`view()` ayni veriye baska bir bakis gibidir; degisiklik asil diziyi de etkiler.

```python
gorunum = dizi.view()
gorunum[0] = 555

print(dizi)     # [555  20  30]
print(gorunum)  # [555  20  30]
```

### sort()

`np.sort()` diziyi sirali halde dondurur; asil dizi degismez.

```python
dizi = np.array([30, 10, 40, 20])

print(np.sort(dizi))  # [10 20 30 40]
print(dizi)           # [30 10 40 20]
```

### where()

`np.where()` kosula uyan elemanlarin indekslerini bulur.

```python
dizi = np.array([10, 20, 30, 20, 40])

sonuc = np.where(dizi == 20)
print(sonuc)       # 20 olanlarin indeksleri
print(dizi[sonuc]) # [20 20]
```

### flat

`flat`, iki boyutlu diziyi eleman eleman gezmek icin kullanilir.

```python
tablo = np.array([[1, 2, 3], [4, 5, 6]])

for sayi in tablo.flat:
    print(sayi)
```

## 7. Filtreleme

Kosullu secim yapmak icin once True/False degerleri ureten bir kosul yazilir.

```python
dizi = np.array([10, 20, 30, 40, 50])

kosul = dizi > 25
print(kosul)       # [False False  True  True  True]
print(dizi[kosul]) # [30 40 50]
```

Kosul dogrudan da yazilabilir:

```python
print(dizi[dizi % 20 == 0])  # [20 40]
print(notlar[notlar >= 70])  # [ 70  85  85 100]
```

## 8. Matematiksel Islemler

NumPy dizilerinde matematiksel islemler tum elemanlara uygulanir.

```python
notlar = np.array([70, 85, 60, 85, 100])

print(notlar + 5)  # [ 75  90  65  90 105]
print(notlar - 10) # [60 75 50 75 90]
print(notlar * 2)  # [140 170 120 170 200]
print(notlar / 2)  # [35.  42.5 30.  42.5 50. ]
```

Bu islemler NumPy fonksiyonlariyla da yazilabilir.

```python
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

print(np.add(a, b))       # toplama: [11 22 33]
print(np.subtract(b, a))  # cikarma: [ 9 18 27]
print(np.multiply(a, b))  # carpma: [10 40 90]
print(np.divide(b, a))    # bolme: [10. 10. 10.]
```

Diger sik kullanilan matematiksel islemler:

```python
dizi = np.array([1, 2, 3, 4])

print(np.power(dizi, 2))   # us alma: [ 1  4  9 16]
print(np.mod(dizi, 2))     # kalan: [1 0 1 0]
print(np.sqrt(dizi))       # karekok
print(np.abs([-3, -1, 2])) # mutlak deger: [3 1 2]
```

## 9. Istatistiksel Islemler

Temel istatistiksel islemler:

```python
notlar = np.array([70, 85, 60, 85, 100])

print(np.sum(notlar))           # toplam
print(np.mean(notlar))          # ortalama
print(np.average(notlar))       # agirliksiz ortalama
print(np.median(notlar))        # medyan, ortanca deger
print(np.min(notlar))           # en kucuk
print(np.max(notlar))           # en buyuk
print(np.std(notlar))           # standart sapma
print(np.var(notlar))           # varyans
print(np.percentile(notlar, 25)) # yuzdelik deger
print(np.quantile(notlar, 0.5))  # ceyreklik/oranli deger, 0.5 medyan demektir
print(np.ptp(notlar))           # aciklik: max - min
print(np.argmin(notlar))        # en kucuk degerin indeksi
print(np.argmax(notlar))        # en buyuk degerin indeksi
```

Bazi islemler dizi uzerinden metot olarak da yazilabilir.

```python
print(notlar.sum())
print(notlar.mean())
print(notlar.std())
print(notlar.var())
print(notlar.max())
print(notlar.min())
```

## 10. Yineleme

NumPy dizileri `for` dongusuyle gezilebilir.

```python
dizi = np.array([10, 20, 30])

for sayi in dizi:
    print(sayi)

tablo = np.array([[1, 2, 3], [4, 5, 6]])

for satir in tablo:
    print(satir)
```

## 11. Rastgele Deger Uretimi

```python
print(np.random.randint(1, 10))          # 1-9 arasi tek tam sayi
print(np.random.randint(1, 10, size=5))  # 5 tane rastgele tam sayi
print(np.random.rand(3))                 # 0-1 arasi 3 rastgele sayi
```

Diziden rastgele eleman secmek:

```python
secenekler = np.array(["Ali", "Ayse", "Mehmet"])
print(np.random.choice(secenekler))
```

Normal dagilima gore sayi uretmek:

```python
veriler = np.random.normal(80, 10, 5)
print(veriler)
```

Kisa anlam:

```text
np.random.normal(ortalama, standart_sapma, adet)
```

## Kisa Ozet

```text
Temel:
np.array(liste)             = NumPy dizisi olusturur
dizi.ndim                   = boyut sayisi
dizi.shape                  = dizinin sekli
dizi.size                   = toplam eleman sayisi
dizi.dtype                  = veri tipi
dizi.astype(tip)            = veri tipini donusturur

Dizi uretimi:
np.zeros(5)                 = 0'lardan dizi olusturur
np.ones(5)                  = 1'lerden dizi olusturur
np.full((2, 3), 7)          = sabit degerli dizi olusturur
np.arange(0, 10, 2)         = aralikli sayilar uretir
np.linspace(0, 10, 5)       = esit aralikli sayilar uretir

Metotlar ve fonksiyonlar:
dizi.reshape(2, 3)          = sekil degistirir
dizi.reshape(-1)            = tek boyuta indirir
np.concatenate((a, b))      = dizileri birlestirir
np.array_split(dizi, adet)  = diziyi parcalara boler
dizi.copy()                 = bagimsiz kopya alir
dizi.view()                 = ayni veriye gorunum alir
np.sort(dizi)               = sirali kopya dondurur
np.where(kosul)             = kosula uyan indeksleri bulur
tablo.flat                  = tabloyu eleman eleman gezdirir

Filtreleme:
dizi[kosul]                 = kosula uyan elemanlari secer

Matematik:
dizi + 5                    = her elemana 5 ekler
dizi * 2                    = her elemani 2 ile carpar
a + b                       = iki diziyi eleman eleman toplar
np.add(a, b)                = toplama
np.subtract(a, b)           = cikarma
np.multiply(a, b)           = carpma
np.divide(a, b)             = bolme
np.power(dizi, 2)           = us alma
np.mod(dizi, 2)             = kalan bulma
np.sqrt(dizi)               = karekok alma
np.abs(dizi)                = mutlak deger alma

Rastgele:
np.random.randint(...)      = rastgele tam sayi uretir
np.random.rand(...)         = 0-1 arasi rastgele sayi uretir
np.random.choice(dizi)      = diziden rastgele eleman secer

Istatistik:
np.sum(dizi)                = toplam
np.mean(dizi)               = ortalama
np.average(dizi)            = ortalama
np.median(dizi)             = ortanca
np.min(dizi)                = en kucuk
np.max(dizi)                = en buyuk
np.std(dizi)                = standart sapma
np.var(dizi)                = varyans
np.percentile(dizi, 25)     = yuzdelik deger
np.quantile(dizi, 0.5)      = oranli/ceyreklik deger
np.ptp(dizi)                = aciklik, max - min
np.argmin(dizi)             = en kucuk degerin indeksi
np.argmax(dizi)             = en buyuk degerin indeksi
```
