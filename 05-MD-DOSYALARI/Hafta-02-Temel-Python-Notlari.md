# Hafta 02 - Temel Python Notlari

Bu hafta Python'un temel yapilari anlatilir: ekrana yazdirma, yorum satirlari, degiskenler, veri tipleri, operatorler, stringler, formatlama ve random modulu.

## 1. print() ve Yorum Satirlari

`print()`, ekrana yazi veya deger yazdirmak icin kullanilir.

```python
print("Python'a hos geldin!")
print("Yas:", 20)
```

Yorum satirlari Python tarafindan calistirilmaz.

```python
# Bu bir yorum satiridir.
yas = 20  # Satir sonunda da yorum yazilabilir.
```

## 2. Degiskenler ve Veri Tipleri

Degiskenler, verileri isim vererek saklamamizi saglar.

```python
isim = "Zeynep"    # str
yas = 21           # int
ortalama = 87.5    # float
ogrenci_mi = True  # bool
```

Tip kontrolu:

```python
print(type(isim))
print(type(yas))
```

Tip donusumu:

```python
int("25")
float("4.5")
str(2026)
bool(0)
```

## 3. Isimlendirme Kurallari

```text
Degisken/fonksiyon = kucuk harf ve alt cizgi: ogrenci_adi
Sinif              = PascalCase: OgrenciBilgisi
Sabit              = buyuk harf: MAKSIMUM_HIZ
```

Dikkat:

```text
Turkce karakter kullanmamaya calis.
Python anahtar kelimelerini degisken adi yapma: if, for, class, return...
Isimler kisa ama anlamli olsun.
```

## 4. Operatorler

Aritmetik operatorler:

```python
a = 10
b = 3

print(a + b)   # toplama
print(a - b)   # cikarma
print(a * b)   # carpma
print(a / b)   # bolme
print(a // b)  # tam bolme
print(a % b)   # kalan
print(a ** b)  # us alma
```

Atama operatorleri:

```python
x = 10
x += 5
x -= 2
x *= 3
x /= 4
```

Karsilastirma ve mantiksal operatorler:

```python
a == b
a != b
a > b
a <= b

(yas >= 18) and ogrenci_mi
(yas < 18) or ogrenci_mi
not ogrenci_mi
```

## 5. Kimlik ve Uyelik Operatorleri

`==` degerleri karsilastirir, `is` ayni nesne mi diye bakar.

```python
liste1 = [1, 2, 3]
liste2 = [1, 2, 3]
liste3 = liste1

print(liste1 == liste2) # True
print(liste1 is liste2) # False
print(liste1 is liste3) # True
```

`in`, bir deger yapinin icinde var mi diye kontrol eder.

```python
meyveler = ["elma", "armut", "muz"]

print("elma" in meyveler)
print("cilek" not in meyveler)
```

## 6. String Temelleri

String, metin tutmak icin kullanilir.

```python
metin = "Merhaba Dunya"

print(metin[0])    # ilk karakter
print(metin[-1])   # son karakter
print(len(metin))  # uzunluk
```

Dilimleme:

```python
print(metin[0:3])
print(metin[:7])
print(metin[8:])
print(metin[::-1])
```

Sik kullanilan string metotlari:

```python
metin = "  Python Programlama  "

metin.strip()
metin.split()
metin.replace("Programlama", "Dersi")
metin.lower()
metin.upper()
metin.find("gram")
metin.count("a")
```

## 7. Formatlama ve Kacis Karakterleri

Degerleri metnin icine yerlestirmek:

```python
isim = "Ahmet"
puan = 93.456

print("Merhaba {}, puanin {:.1f}".format(isim, puan))
print(f"Merhaba {isim}, puanin {puan:.1f}")
```

Kacis karakterleri:

```text
\n = yeni satir
\t = tab boslugu
\" = cift tirnak
\\ = ters slash
```

Raw string:

```python
yol = r"C:\Users\jarvis\Desktop"
```

## 8. Global ve Yerel Degiskenler

Fonksiyon icinde olusan degisken yereldir. Fonksiyon disindaki degisken globaldir.

```python
mesaj = "Merhaba"

def yaz():
    mesaj = "Yerel mesaj"
    print(mesaj)

yaz()
print(mesaj)
```

Global degiskeni fonksiyon icinde degistirmek icin:

```python
sayac = 0

def arttir():
    global sayac
    sayac += 1
```

## 9. random Modulu

```python
import random

random.random()              # 0-1 arasi ondalikli sayi
random.randint(1, 10)        # 1-10 arasi tam sayi
random.randrange(0, 20, 2)   # belirli aralik ve adim
random.choice(["A", "B"])    # tek eleman secer
random.sample(["A", "B", "C"], 2) # tekrar etmeden secer
random.choices(["A", "B"], k=3)   # tekrarli secim
```

Listeyi yerinde karistirma:

```python
kartlar = ["A", "K", "Q", "J"]
random.shuffle(kartlar)
```

`seed()`, ayni rastgele sonuclari tekrar uretmek icin kullanilir.

```python
random.seed(42)
print(random.randint(1, 100))
```

## Kisa Ozet

```text
print()       = ekrana yazdirir
type()        = veri tipini gosterir
int(), str()  = tip donusumu
and/or/not    = mantiksal operatorler
is            = ayni nesne mi?
in            = icinde var mi?
len()         = uzunluk
strip()       = bosluk temizler
split()       = parcalara ayirir
replace()     = metni degistirir
f-string      = modern formatlama
random        = rastgele islemler
```

