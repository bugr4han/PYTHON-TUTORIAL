# ------------------------------------------------------------
# SORU 06 - SQLite ile Guncelleme ve Silme Islemleri
# ------------------------------------------------------------
# SQLite veritabaninda bulunan ogrenci kayitlari uzerinde guncelleme ve silme
# islemi yapan bir program yaziniz.
#
# Istenenler:
# - Daha once olusturulan ogrenciler tablosundan bir ogrencinin notunu
#   guncelleyiniz.
# - Belirli bir id degerine sahip ogrenci kaydini siliniz.
# - Her islemden sonra tablodaki guncel kayitlari ekrana yazdiriniz.
# - UPDATE, DELETE, WHERE, commit() ve cursor kullanimi yer alsin.

import sqlite3

baglanti = sqlite3.connect("okul.db")
cursor = baglanti.cursor()

cursor.execute("UPDATE ogrenciler SET not_alani = 95 WHERE id = 1")
baglanti.commit()
cursor.execute("SELECT * FROM ogrenciler")
print("Guncellemeden sonra:", cursor.fetchall())

cursor.execute("DELETE FROM ogrenciler WHERE id = 3")
baglanti.commit()
cursor.execute("SELECT * FROM ogrenciler")
print("Silmeden sonra:", cursor.fetchall())

baglanti.close()
