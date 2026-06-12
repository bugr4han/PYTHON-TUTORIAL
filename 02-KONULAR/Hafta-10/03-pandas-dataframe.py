# ------------------------------------------------------------
# 3) PANDAS DATAFRAME
# ------------------------------------------------------------

import pandas as pd

veri = {
    "ad": ["Ali", "Ayse", "Mehmet"],  # ad sutunu
    "sinif": ["A", "A", "B"],  # sinif sutunu
    "not": [80, 90, 70],  # not sutunu
}

df = pd.DataFrame(veri)  # sozlukten DataFrame olusturma

print(df)  # tum tabloyu yazdirir
print(df["ad"])  # sadece ad sutununu getirir
print(df[["ad", "not"]])  # ad ve not sutunlarini getirir
print(df.shape)  # kac satir kac sutun oldugunu gosterir
