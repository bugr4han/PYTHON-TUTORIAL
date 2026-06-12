# ------------------------------------------------------------
# 8) PANDAS BIRLESTIRME
# ------------------------------------------------------------

import pandas as pd

df1 = pd.DataFrame({"ad": ["Ali", "Ayse"], "not": [80, 90]})
df2 = pd.DataFrame({"ad": ["Mehmet", "Zeynep"], "not": [70, 100]})

alt_alta = pd.concat([df1, df2])  # iki tabloyu alt alta ekler
print(alt_alta)

ogrenciler = pd.DataFrame({"id": [1, 2], "ad": ["Ali", "Ayse"]})
notlar = pd.DataFrame({"id": [1, 2], "not": [80, 90]})

birlesik = pd.merge(ogrenciler, notlar, on="id")  # id sutununa gore birlestirir
print(birlesik)
