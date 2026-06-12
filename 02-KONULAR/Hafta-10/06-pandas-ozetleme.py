# ------------------------------------------------------------
# 6) PANDAS OZETLEME
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, 90, 70]})

print(df.head())  # ilk 5 satiri gosterir
print(df.tail())  # son 5 satiri gosterir
print(df.info())  # tablo hakkinda bilgi verir
print(df.describe())  # sayisal sutunlari ozetler
print(df["not"].mean())  # not ortalamasi
