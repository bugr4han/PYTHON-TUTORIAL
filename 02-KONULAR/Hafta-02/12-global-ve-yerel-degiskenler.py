# ============================================================
# GLOBAL VE YEREL DEGISKENLER
# ============================================================

mesaj = "Merhaba"

def global_okuma():
    print("Fonksiyon icinden global degere eristik:", mesaj)

def yerel_ornek():
    mesaj = "Yerel mesaj"
    print("Fonksiyon icindeki yerel deger:", mesaj)

global_okuma()
yerel_ornek()
print("Fonksiyon disinda mesaj hala:", mesaj)

sayac = 0

def arttir():
    global sayac
    sayac += 1

arttir()
print("Global degisen sayac:", sayac)
