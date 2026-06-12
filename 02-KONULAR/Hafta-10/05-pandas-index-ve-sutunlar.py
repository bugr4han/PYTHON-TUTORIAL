# ------------------------------------------------------------
# 5) PANDAS INDEX VE SUTUNLAR
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse"], "not": [80, 90]})

print(df.index)  # satir indexlerini gosterir
print(df.columns)  # sutun adlarini gosterir

df.index = ["ogr1", "ogr2"]  # satir isimlerini degistirir
print(df)

df.columns = ["isim", "puan"]  # sutun isimlerini degistirir
print(df)
