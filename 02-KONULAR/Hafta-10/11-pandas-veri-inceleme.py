# ------------------------------------------------------------
# 11) PANDAS VERI INCELEME
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, 90, 70]})

print(df.head(2))  # ilk 2 satiri gosterir
print(df.tail(1))  # son 1 satiri gosterir
print(df.shape)  # satir ve sutun sayisi
print(df.columns)  # sutun adlari
print(df.dtypes)  # sutunlarin veri tipleri
