# ------------------------------------------------------------
# 6) SQLITE VERI OKUMA
# ------------------------------------------------------------
# SELECT, tablodan veri okur.
# WHERE, kosula gore filtreleme yapar.
# fetchall(), tum sonuclari liste olarak getirir.
# fetchone(), tek satir getirir.
# fetchmany(sayi), belirtilen sayi kadar satir getirir.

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
baglan.commit()

imlec.execute("SELECT * FROM rehber")
print("Tum kayitlar:", imlec.fetchall())
imlec.execute("SELECT * FROM rehber")
print("Ilk 2 kayit:", imlec.fetchmany(2))
imlec.execute("SELECT * FROM rehber WHERE Ad=?", ("Ahmet",))
print("Ahmet kaydi:", imlec.fetchone())

baglan.close()