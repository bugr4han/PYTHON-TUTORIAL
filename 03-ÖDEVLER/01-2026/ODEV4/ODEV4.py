import sqlite3

class MetinKarsilastirici:
    def __init__(self):
        self.baglanti = sqlite3.connect("metinlerim.db")
        self.imlec = self.baglanti.cursor()
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS metinler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                metin1 TEXT,
                metin2 TEXT,
                benzerlik REAL
            )
        """)
        self.baglanti.commit()

    def kelimeler(self, metin):
        metin = metin.lower()
        temiz_metin = ""
        for karakter in metin:
            if karakter.isalpha() or karakter == " ":
                temiz_metin += karakter
        return set(temiz_metin.split())

    def jaccard(self, metin1, metin2):
        kume1 = self.kelimeler(metin1)
        kume2 = self.kelimeler(metin2)
        kesisim = kume1 & kume2
        birlesim = kume1 | kume2
        if len(birlesim) == 0: return 0.0
        return (len(kesisim) / len(birlesim)) * 100

    def kaydet(self, metin1, metin2, benzerlik):
        self.imlec.execute(
            """
            INSERT INTO metinler (metin1, metin2, benzerlik)
            VALUES (?, ?, ?)
            """, (metin1, metin2, benzerlik)
        )
        self.baglanti.commit()

    def metinleri_kaydet(self, metin1, metin2):
        self.imlec.execute(
            """
            INSERT INTO metinler (metin1, metin2)
            VALUES (?, ?)
            """, (metin1, metin2)
        )
        self.baglanti.commit()
        
    def benzerlik_guncelle(self, benzerlik):
        self.imlec.execute("UPDATE metinler SET benzerlik = ? WHERE id = ?", (benzerlik, self.imlec.lastrowid))
        self.baglanti.commit()

    def goster(self):
        self.imlec.execute("SELECT * FROM metinler WHERE id = ?", (self.imlec.lastrowid,))
        satir = self.imlec.fetchone()
        print("\n-------------------------------------")
        print(f"ID              : {satir[0]}")
        print(f"Metin 1         : {satir[1]}")
        print(f"Metin 2         : {satir[2]}")
        print(f"Benzerlik Oranı : %{satir[3]}")
        print("-------------------------------------\n")

    def hepsini_goster(self):
        self.imlec.execute("SELECT * FROM metinler")
        satirlar = self.imlec.fetchall()
        print("\n-------------------------------------")
        for satir in satirlar:
            print(f"ID              : {satir[0]}")
            print(f"Metin 1         : {satir[1]}")
            print(f"Metin 2         : {satir[2]}")
            print(f"Benzerlik Oranı : %{satir[3]}")
            print("-------------------------------------")
        print()

    def baglantiyi_kapat(self):
        self.baglanti.close()

def main():
    print("==============================")
    print("Metin Benzerlik Karşılaştırıcı")
    print("==============================")

    uygulama = MetinKarsilastirici()

    metin1 = input("1. metni girin: ")
    metin2 = input("2. metni girin: ")
    benzerlik = uygulama.jaccard(metin1, metin2)

    # uygulama.kaydet(metin1, metin2, benzerlik)
    uygulama.metinleri_kaydet(metin1, metin2)
    uygulama.benzerlik_guncelle(benzerlik)

    uygulama.goster()
    #uygulama.hepsini_goster()
    uygulama.baglantiyi_kapat()

if __name__ == "__main__":
    main()