# ------------------------------------------------------------
# SORU 05 - SQLite ile Tablo Olusturma ve Veri Ekleme
# ------------------------------------------------------------
# SQLite kullanarak basit bir ogrenci veritabani uygulamasi yaziniz.
#
# Istenenler:
# - "okul.db" adinda bir veritabani olusturunuz.
# - "ogrenciler" adinda bir tablo tanimlayiniz.
# - Tabloda id, ad, soyad ve not_alani sutunlari bulunsun.
# - En az 3 ogrenci kaydi ekleyiniz.
# - Eklenen kayitlari SELECT sorgusu ile okuyup ekrana yazdiriniz.
# - commit() ve close() islemlerini dogru yerde kullaniniz.

import sqlite3

baglanti = sqlite3.connect("okul.db")
cursor = baglanti.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS ogrenciler(
               id INTEGER PRIMARY KEY,
               ad TEXT,
               soyad TEXT,
               not_alani INTEGER)""")

ogrenciler = [(1, "Ali", "Yilmaz", 80),
              (2, "Ayse", "Kaya", 90),
              (3, "Can", "Demir", 70)]

cursor.executemany("INSERT OR REPLACE INTO ogrenciler VALUES (?, ?, ?, ?)",
                   ogrenciler)
baglanti.commit()

cursor.execute("SELECT * FROM ogrenciler")
print(cursor.fetchall())

baglanti.close()
