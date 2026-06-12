# ------------------------------------------------------------
# 4) PANDAS LOC VE ILOC
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame(
    {"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, 90, 70]},
    index=["ogr1", "ogr2", "ogr3"],  # satirlara isim verdik
)

print(df.loc["ogr1"])  # satir adina gore secim yapar
print(df.loc["ogr2", "not"])  # ogr2 satirindaki not degeri

print(df.iloc[0])  # sira numarasina gore ilk satir
print(df.iloc[1, 1])  # 2. satir 2. sutun
