# ------------------------------------------------------------
# 4) SQLITE TABLO OLUSTURMA
# ------------------------------------------------------------
# CREATE TABLE, veritabaninda tablo olusturur.
# IF NOT EXISTS, tablo varsa hata vermeden devam eder.
# TEXT metin, INT tam sayi veri tipidir.

import sqlite3
baglan = sqlite3.connect("veritabanim.db")
imlec = baglan.cursor()
imlec.execute("CREATE TABLE IF NOT EXISTS rehber(Ad TEXT, Soyad TEXT, Tel INT)")
baglan.commit()
baglan.close()