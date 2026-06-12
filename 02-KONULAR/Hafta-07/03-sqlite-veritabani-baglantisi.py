# ------------------------------------------------------------
# 3) SQLITE VERITABANI BAGLANTISI
# ------------------------------------------------------------
# sqlite3, Python ile SQLite veritabani kullanmak icin eklenir.
# connect(), veritabanina baglanir; dosya yoksa olusturur.
# cursor(), SQL komutlarini calistirmak icin kullanilir.
# close(), baglantiyi kapatir.

import sqlite3
baglan = sqlite3.connect("veritabanim.db")
imlec = baglan.cursor()
print("Baglanti olustu.")
print("Imlec:", imlec)
baglan.close()