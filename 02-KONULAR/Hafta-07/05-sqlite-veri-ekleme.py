# ------------------------------------------------------------
# 5) SQLITE VERI EKLEME
# ------------------------------------------------------------
# INSERT INTO, tabloya yeni kayit ekler.
# ? kullanimi, degiskenleri SQL sorgusuna guvenli aktarir.
# executemany(), birden fazla kaydi tek seferde ekler.
# execute(), tek bir kaydi eklemek icin kullanilabilir.

import sqlite3

kayitlar = [
    ("Ahmet", "Konya", 123),
    ("Hakan", "Ankara", 121212),
    ("Ayse", "Adana", 555),
]

baglan = sqlite3.connect("veritabanim.db")
imlec = baglan.cursor()
imlec.execute("CREATE TABLE IF NOT EXISTS rehber(Ad TEXT, Soyad TEXT, Tel INT)")
imlec.execute("DELETE FROM rehber")
imlec.executemany("INSERT INTO rehber VALUES(?, ?, ?)", kayitlar)

# Tek tek ekleme ornegi:
imlec.execute("INSERT INTO rehber VALUES(?, ?, ?)", ("Mehmet", "Bursa", 444))
imlec.execute("INSERT INTO rehber VALUES(?, ?, ?)", ("Zeynep", "Izmir", 333))
imlec.execute("INSERT INTO rehber VALUES(?, ?, ?)", ("Can", "Antalya", 222))

# kayitlar listesindeki verileri dongu ile tek tek ekleme ornegi:
for kayit in kayitlar:
    imlec.execute("INSERT INTO rehber VALUES(?, ?, ?)", kayit)

baglan.commit()
baglan.close()