# Hafta 07 - Dosya Islemleri ve SQLite Notlari

Bu hafta dosya okuma-yazma, dosya imleci, SQLite veritabani baglantisi ve temel SQL islemleri anlatilir.

## 1. Dosya Acma

`open()`, dosya acmak icin kullanilir.

```python
dosya = open("telefon.txt", "w", encoding="utf-8")
dosya.write("Ali\n")
dosya.close()
```

Dosya kipleri:

```text
"w"  = yazma, eski icerigi siler
"a"  = sona ekleme
"r"  = okuma
"r+" = hem okuma hem yazma
```

## 2. Yazma Metotlari

```python
dosya.write("Ali\n")
dosya.writelines(["Ali\n", "Ayse\n", "Zeynep\n"])
```

`writelines()` otomatik satir atlamaz. Satir sonuna `\n` eklemek gerekir.

## 3. Okuma Metotlari

```python
icerik = dosya.read()       # tum dosya
satir = dosya.readline()    # tek satir
satirlar = dosya.readlines()# tum satirlar liste olarak
```

## 4. Dosya Imleci

Dosya okurken/yazarken imlec hangi konumda oldugunu belirler.

```python
dosya.tell() # mevcut konum
dosya.seek(0)# basa don
dosya.read(5)# 5 karakter oku
```

## 5. SQLite Baglantisi

```python
import sqlite3

baglan = sqlite3.connect("veritabanim.db")
imlec = baglan.cursor()
baglan.close()
```

```text
connect() = veritabanina baglanir
cursor()  = SQL komutlarini calistirir
commit()  = degisiklikleri kaydeder
close()   = baglantiyi kapatir
```

## 6. Tablo Olusturma

```python
imlec.execute("""
CREATE TABLE IF NOT EXISTS rehber(
    Ad TEXT,
    Soyad TEXT,
    Tel INT
)
""")

baglan.commit()
```

`IF NOT EXISTS`, tablo varsa hata vermeden devam eder.

## 7. Veri Ekleme

Tek kayit:

```python
imlec.execute("INSERT INTO rehber VALUES(?, ?, ?)", ("Ali", "Konya", 123))
```

Birden fazla kayit:

```python
kayitlar = [
    ("Ahmet", "Konya", 123),
    ("Ayse", "Adana", 555),
]

imlec.executemany("INSERT INTO rehber VALUES(?, ?, ?)", kayitlar)
baglan.commit()
```

`?`, degerleri SQL sorgusuna guvenli aktarmak icin kullanilir.

## 8. Veri Okuma

```python
imlec.execute("SELECT * FROM rehber")
print(imlec.fetchall())
```

```python
imlec.execute("SELECT * FROM rehber WHERE Ad=?", ("Ahmet",))
print(imlec.fetchone())
```

```text
fetchall()      = tum sonuclari getirir
fetchone()      = tek satir getirir
fetchmany(2)    = belirtilen sayida satir getirir
WHERE           = kosula gore filtreler
```

## 9. Veri Guncelleme ve Silme

Guncelleme:

```python
imlec.execute("UPDATE rehber SET Tel=? WHERE Ad=?", (55555, "Hakan"))
baglan.commit()
```

Silme:

```python
imlec.execute("DELETE FROM rehber WHERE Ad=?", ("Ayse",))
baglan.commit()
```

Dikkat: `WHERE` yazilmazsa tum kayitlar etkilenebilir.

## Kisa Ozet

```text
open()          = dosya acar
write()         = dosyaya yazar
writelines()    = listeyi dosyaya yazar
read()          = tum dosyayi okur
readline()      = tek satir okur
readlines()     = satirlari liste yapar
tell()          = imlec konumu
seek(0)         = basa doner
sqlite3.connect = veritabanina baglanir
cursor()        = SQL calistirir
execute()       = tek SQL calistirir
executemany()   = coklu kayit ekler
commit()        = kaydeder
SELECT          = veri okur
INSERT          = veri ekler
UPDATE          = veri gunceller
DELETE          = veri siler
```

