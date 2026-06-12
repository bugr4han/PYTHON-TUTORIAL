# ------------------------------------------------------------
# SORU 11 - Pandas DataFrame Temelleri
# ------------------------------------------------------------
# Pandas kullanarak urun bilgilerinden olusan bir DataFrame hazirlayiniz.
#
# Istenenler:
# - Urun adi, kategori, fiyat ve stok sutunlari olsun.
# - En az 6 urun kaydi giriniz.
# - DataFrame'in ilk 3 satirini ekrana yazdiriniz.
# - Sadece fiyat sutununu goruntuleyiniz.
# - Fiyati 1000 TL'den buyuk olan urunleri filtreleyiniz.
# - Toplam stok miktarini hesaplayiniz.

import pandas as pd

veriler = {
    "urun": ["Klavye", "Fare", "Monitor", "Telefon", "Kulaklik", "Tablet"],
    "kategori": ["Bilgisayar", "Bilgisayar", "Bilgisayar",
                 "Mobil", "Mobil", "Mobil"],
    "fiyat": [800, 400, 5000, 12000, 900, 7000],
    "stok": [10, 20, 5, 8, 15, 4]
}

df = pd.DataFrame(veriler)

print(df.head(3))
print(df["fiyat"])
print(df[df["fiyat"] > 1000])
print("Toplam stok:", df["stok"].sum())
