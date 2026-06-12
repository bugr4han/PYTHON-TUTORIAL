# Hafta 04 - Kosullar ve Donguler Notlari

Bu hafta kosullu ifadeler, mantiksal baglaclar, `while`, `for`, `range`, dongu kontrol yapilari ve list comprehension anlatilir.

## 1. Mantiksal Baglaclar

Birden fazla kosulu birlikte kontrol etmek icin kullanilir.

```python
a = 200
b = 33
c = 500

if a > b and c > a:
    print("Iki kosul da dogru")
```

```text
and = tum kosullar dogruysa True
or  = kosullardan biri dogruysa True
not = sonucu tersine cevirir
```

## 2. Ic Ice Kosullar ve pass

```python
x = 41

if x > 10:
    print("10'dan buyuk")
    if x > 20:
        print("20'den de buyuk")
```

`pass`, kod blogunu gecici olarak bos birakmak icin kullanilir.

```python
if x > 100:
    pass
```

## 3. while Dongusu

`while`, kosul dogru oldugu surece calisir.

```python
sayac = 1

while sayac < 6:
    print(sayac)
    sayac += 1
```

`break`, donguyu tamamen bitirir.

```python
i = 1

while i < 6:
    if i == 3:
        break
    print(i)
    i += 1
```

`continue`, sadece o turu atlar.

```python
i = 0

while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)
```

## 4. for Dongusu ve range()

`for`, liste, string ve benzeri yapilar uzerinde gezinmek icin kullanilir.

```python
for sehir in ["Ankara", "Konya", "Istanbul"]:
    print(sehir)
```

String uzerinde gezinme:

```python
for harf in "Konya":
    print(harf)
```

`range()` sayi araligi uretir.

```python
for x in range(5):
    print(x)

for x in range(2, 10, 2):
    print(x)
```

## 5. Ic Ice Donguler

Bir dongunun icinde baska bir dongu kullanilabilir.

```python
renkler = ["Kirmizi", "Mavi"]
araclar = ["Araba", "Motor"]

for renk in renkler:
    for arac in araclar:
        print(renk, arac)
```

Yildizlarla sekil:

```python
for i in range(1, 6):
    print("*" * i)
```

## 6. Dongu else Blogu

Dongu `break` ile bitmezse `else` calisir.

```python
for x in range(3):
    print(x)
else:
    print("Dongu normal bitti")
```

Eger `break` calisirsa `else` calismaz.

## 7. Koleksiyonlarda Gezinme

Liste:

```python
diller = ["Python", "Java", "Go"]

for dil in diller:
    print(dil)
```

Dictionary:

```python
sozluk = {"Konya": "42", "Ankara": "06"}

for sehir, plaka in sozluk.items():
    print(sehir, plaka)
```

## 8. List Comprehension

Liste olusturmanin kisa yoludur.

```python
list1 = ["A", "B", "C"]

sonuc = [x for x in list1]
print(sonuc)
```

Ic ice kullanim:

```python
list1 = ["A", "B", "C"]
list2 = [1, 2, 3]

sonuc = [(x, y) for x in list1 for y in list2]
```

## Kisa Ozet

```text
if              = kosul kontrolu
and/or/not      = mantiksal baglaclar
pass            = bos blok birakir
while           = kosul dogruyken tekrar eder
for             = koleksiyon uzerinde gezer
range()         = sayi araligi uretir
break           = donguyu bitirir
continue        = o turu atlar
else            = dongu normal biterse calisir
items()         = dictionary anahtar-deger verir
[x for x in ...]= list comprehension
```

