# ------------------------------------------------------------
# 16) PANDAS ISTATISTIKSEL ISLEMLER
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, 90, 70]})

print(df["not"].mean())  # ortalama
print(df["not"].median())  # ortadaki deger
print(df["not"].min())  # en kucuk not
print(df["not"].max())  # en buyuk not
print(df["not"].sum())  # toplam
print(df["not"].std())  # standart sapma
