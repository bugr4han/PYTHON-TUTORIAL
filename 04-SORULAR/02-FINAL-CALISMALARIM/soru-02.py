# ------------------------------------------------------------
# SORU 02 - NumPy ve Pandas Istatistik Metotlari
# ------------------------------------------------------------
# Asagida ogrencilerin ad, bolum ve sinav notlari verilmistir.
# Bu verileri kullanarak NumPy ve Pandas ile istatistiksel hesaplamalar
# yapan bir program yaziniz.
#
# Istenenler:
# - Verileri bir Pandas DataFrame'e donusturunuz.
# - Not sutununu bir NumPy dizisine donusturunuz.
# - NumPy metotlariyla notlarin ortalamasini, medyanini, en dusuk degerini,
#   en yuksek degerini, toplamini ve standart sapmasini hesaplayiniz.
# - Ayni islemleri Pandas istatistik metotlariyla tekrar hesaplayiniz.
# - Pandas kullanarak bolumlere gore not ortalamalarini hesaplayiniz.
# - DataFrame'in genel istatistiksel ozetini describe() ile yazdiriniz.
#
# Not:
# NumPy std() metodu varsayilan olarak ddof=0 kullanir. Iki kutuphanede
# ayni sonucu elde etmek icin Pandas std() metodunda da ddof=0 kullaniniz.

import numpy as np
import pandas as pd


veriler = {
    "ad": ["Ali", "Ayse", "Mehmet", "Zeynep", "Can", "Elif"],
    "bolum": ["Yazilim", "Yazilim", "Tasarim", "Tasarim", "Yazilim", "Tasarim"],
    "not": [70, 85, 60, 90, 75, 80],
}

df = pd.DataFrame(veriler)
notlar = df["not"].to_numpy()

print("OGRENCI TABLOSU")
print(df)

print("\nNUMPY ISTATISTIKLERI")
print(f"Ortalama       : {np.mean(notlar):.2f}")
print(f"Medyan         : {np.median(notlar):.2f}")
print(f"En dusuk not   : {np.min(notlar)}")
print(f"En yuksek not  : {np.max(notlar)}")
print(f"Notlar toplami : {np.sum(notlar)}")
print(f"Standart sapma : {np.std(notlar):.2f}")

print("\nPANDAS ISTATISTIKLERI")
print(f"Ortalama       : {df['not'].mean():.2f}")
print(f"Medyan         : {df['not'].median():.2f}")
print(f"En dusuk not   : {df['not'].min()}")
print(f"En yuksek not  : {df['not'].max()}")
print(f"Notlar toplami : {df['not'].sum()}")
print(f"Standart sapma : {df['not'].std(ddof=0):.2f}")

print("\nBOLUMLERE GORE NOT ORTALAMALARI")
print(df.groupby("bolum")["not"].mean())

print("\nGENEL ISTATISTIKSEL OZET")
print(df["not"].describe())
