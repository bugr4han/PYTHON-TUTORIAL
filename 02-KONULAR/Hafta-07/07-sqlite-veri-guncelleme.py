# ------------------------------------------------------------
# 7) SQLITE VERI GUNCELLEME
# ------------------------------------------------------------
# UPDATE, tablodaki var olan veriyi degistirir.
# SET, hangi alanin yeni deger alacagini belirtir.
# WHERE, sadece istenen kaydin guncellenmesini saglar.

import sqlite3
baglan = sqlite3.connect("veritabanim.db")
imlec = baglan.cursor()
kayitlar = [
    ("Ahmet", "Konya", 123),
    ("Hakan", "Ankara", 121212),
    ("Ayse", "Adana", 555),
]
imlec.execute("CREATE TABLE IF NOT EXISTS rehber(Ad TEXT, Soyad TEXT, Tel INT)")
imlec.execute("DELETE FROM rehber")
imlec.executemany("INSERT INTO rehber VALUES(?, ?, ?)", kayitlar)

imlec.execute("UPDATE rehber SET Tel=? WHERE Ad=?", (55555, "Hakan"))
baglan.commit()

imlec.execute("SELECT * FROM rehber")
print("Guncel tablo:", imlec.fetchall())
baglan.close()