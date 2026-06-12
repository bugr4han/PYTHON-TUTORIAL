# Hafta 03 - Koleksiyonlar Notlari

Bu haftada Python'da birden fazla veriyi tutmak icin kullanilan temel koleksiyonlari goruyoruz:

```text
list        = sirali, degistirilebilir
tuple       = sirali, degistirilemez
set         = sirasiz, tekrarsiz
dictionary  = anahtar-deger yapisi
```

Bu notta en cok kullanilan `list`, `set` ve `dictionary` yapilari ozetlenmistir.

## 1. Liste

Liste, birden fazla veriyi sirali sekilde tutar. Degistirilebilir.

```python
notlar = [70, 85, 60, 85, 100]

print(notlar[0])   # 70
print(notlar[-1])  # 100
```

### Listeye Eleman Ekleme

```python
notlar.append(90)       # sona tek eleman ekler
notlar.extend([50, 95]) # baska listenin elemanlarini ekler
notlar.insert(2, 75)    # 2. indexe 75 ekler
```

Kisa fark:

```text
append() = verilen seyi tek eleman olarak ekler
extend() = listenin elemanlarini tek tek ekler
insert() = istenen indexe eleman ekler
```

## 2. Listeden Eleman Silme

```python
notlar.remove(85) # ilk gordugu 85 degerini siler
notlar.pop(2)     # 2. indexteki elemani siler ve dondurur
notlar.pop()      # son elemani siler
notlar.clear()    # listeyi tamamen bosaltir
```

## 3. Liste Arama, Sayma ve Siralama

```python
notlar = [70, 85, 60, 85, 100]

print(notlar.index(85)) # 85'in ilk indexi
print(notlar.count(85)) # 85 kac kez geciyor?
print(len(notlar))      # eleman sayisi
print(sum(notlar))      # toplam
```

Siralama:

```python
notlar.sort()                 # listeyi yerinde siralar
notlar.sort(reverse=True)     # buyukten kucuge siralar
sirali = sorted(notlar)       # yeni sirali liste dondurur
notlar.reverse()              # mevcut sirayi ters cevirir
```

Kisa fark:

```text
sort()   = asil listeyi degistirir
sorted() = yeni liste dondurur
```

## 4. Liste Kopyalama

Listeyi `=` ile baska degiskene verirsek iki degisken ayni listeyi gosterebilir. Bagimsiz kopya icin `copy()` kullanilir.

```python
notlar = [70, 85, 60]
kopya = notlar.copy()

kopya.append(100)

print(notlar) # [70, 85, 60]
print(kopya)  # [70, 85, 60, 100]
```

## 5. Dictionary

Dictionary, verileri anahtar-deger yapisinda tutar.

```python
ogrenci = {
    "ad": "Ali",
    "not": 85,
    "sinif": "10A"
}
```

```text
"ad"  = anahtar
"Ali" = deger
```

Degere ulasma:

```python
print(ogrenci["ad"])       # Ali
print(ogrenci.get("not"))  # 85
```

`get()` olmayan anahtarda hata vermez:

```python
print(ogrenci.get("okul"))              # None
print(ogrenci.get("okul", "Yok"))       # Yok
```

## 6. Dictionary Guncelleme ve Silme

```python
ogrenci["not"] = 90          # var olan degeri degistirir
ogrenci["okul"] = "Ataturk"  # yeni anahtar ekler
ogrenci.pop("sinif")         # anahtari siler
ogrenci.clear()              # tamamen bosaltir
```

Birden fazla ekleme/guncelleme:

```python
ogrenci.update({
    "not": 95,
    "okul": "Ataturk"
})
```

## 7. Dictionary Uzerinde Gezinme

```python
ogrenci = {"ad": "Ali", "not": 85, "sinif": "10A"}

print(ogrenci.keys())   # anahtarlar
print(ogrenci.values()) # degerler
print(ogrenci.items())  # anahtar-deger ciftleri
```

```python
for anahtar, deger in ogrenci.items():
    print(anahtar, deger)
```

Onemli:

```python
print("ad" in ogrenci) # True
```

`in`, dictionary icinde degerlere degil anahtarlara bakar.

## 8. Set

Set, tekrar eden elemanlari tutmayan veri tipidir. Sirali degildir.

```python
notlar = {70, 85, 60, 85, 100}

print(notlar) # 85 sadece bir kez tutulur
```

Bos set:

```python
bos_set = set()
```

Onemli:

```text
{}      = bos dictionary
set()   = bos set
```

## 9. Set Metotlari

```python
notlar = {70, 85, 60, 100}

notlar.add(90)      # eleman ekler
notlar.remove(60)   # eleman siler, yoksa hata verir
notlar.discard(50)  # eleman yoksa hata vermez
notlar.pop()        # rastgele eleman siler
notlar.clear()      # seti bosaltir
```

Eleman kontrolu:

```python
print(85 in notlar)
```

## 10. Set Islemleri

```python
a = {70, 85, 60, 100}
b = {50, 60, 95}

print(a.union(b))        # tum elemanlar
print(a.intersection(b)) # ortak elemanlar
print(a.difference(b))   # a'da olup b'de olmayanlar
```

Kisa anlam:

```text
union()        = birlesim
intersection() = kesisim
difference()   = fark
```

## Kisa Ozet

```text
list.append(x)          = sona eleman ekler
list.extend([...])      = birden fazla eleman ekler
list.insert(i, x)       = indexe eleman ekler
list.remove(x)          = degeri siler
list.pop(i)             = indexteki elemani siler
list.sort()             = listeyi siralar
sorted(list)            = yeni sirali liste dondurur
list.copy()             = bagimsiz kopya alir

dict["anahtar"]         = degere ulasir
dict.get("anahtar")     = guvenli deger getirir
dict.keys()             = anahtarlari verir
dict.values()           = degerleri verir
dict.items()            = anahtar-deger ciftleri
dict.update({...})      = ekleme/guncelleme yapar
dict.pop("anahtar")     = anahtari siler

set.add(x)              = sete eleman ekler
set.remove(x)           = eleman siler, yoksa hata verir
set.discard(x)          = eleman siler, yoksa hata vermez
set.union(diger)        = birlesim
set.intersection(diger) = kesisim
set.difference(diger)   = fark
```
