# ------------------------------------------------------------
# 8) SQLITE VERI SILME
# ------------------------------------------------------------
# DELETE FROM, tablodan kayit siler.
# WHERE, sadece belirtilen kaydin silinmesini saglar.
# WHERE yazilmazsa tablodaki tum kayitlar silinebilir.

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

imlec.execute("DELETE FROM rehber WHERE Ad=?", ("Ayse",))
baglan.commit()

imlec.execute("SELECT * FROM rehber")
print("Silme sonrasi:", imlec.fetchall())
baglan.close()