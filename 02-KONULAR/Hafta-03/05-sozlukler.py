# ------------------------------------------------------------
# 6) SOZLUKLER
# ------------------------------------------------------------

print("Sozlukler, verileri anahtar-deger yapisinda tutar.")
print("Her bilgiye bir anahtar ile ulasilir.\n")

araba = {
    "marka": "Ford",
    "model": "Mustang",
    "yil": 1964,
}

print("Sozluk:", araba)
print("model ->", araba["model"])
print("yil   ->", araba.get("yil"))
print("keys  ->", araba.keys())
print("values->", araba.values())

print("\nAciklama:")
print("- Kose parantez ile anahtarin degerine dogrudan ulasilir.")
print("- get() metodu, anahtar yoksa hata vermeden guvenli sekilde deger getirir.")
print("- keys() tum anahtarlari verir.")
print("- values() tum degerleri verir.")

# Yeni eleman ekleme ve guncelleme
araba["renk"] = "Kirmizi"
araba.update({"yil": 2020})

print("\nGuncellenmis sozluk:", araba)

print("\nSozluk uzerinde dongu:")
for x in araba.keys(): # Anahtarları alt alta yazdırır
    print(x) # brand year model
for x in araba.values(): # Değerleri alt alta yazdırır
    print(x) # Ford 1964 Mustang
for x, y in araba.items(): # Anahtarları ve Değerleri yan yana ve alt alta yazdırır
    print(x, y)
for anahtar, deger in araba.items():
    print(f"{anahtar} => {deger}")

# Eleman silme
orijinal = {"marka": "Ford", "model": "Mustang", "yil": 1964, "renk": "Kirmizi"}
print("\nOrijinal sozluk:", orijinal)

orijinal.pop("model")      # Belirtilen anahtari siler
del orijinal["renk"]       # Anahtari tamamen siler

print("Silme sonrasi:", orijinal)

# Kopyalama
kopya = orijinal.copy()
orijinal["yil"] = 2025

print("\nKopyalama ornegi:")
print("Degisen orijinal:", orijinal)
print("Saglam kopya    :", kopya)

# Ic ice sozluk
ailem = {
    "cocuk1": {"ad": "Ali", "dogum_yili": 2004},
    "cocuk2": {"ad": "Hasan", "dogum_yili": 2007},
}

print("\nIc ice sozluk ornegi:")
print(ailem)
print("cocuk1 adi ->", ailem["cocuk1"]["ad"])