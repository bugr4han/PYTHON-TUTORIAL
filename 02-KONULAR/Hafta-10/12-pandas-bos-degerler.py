# ------------------------------------------------------------
# 12) PANDAS BOS DEGERLER
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, None, 70]})

print(df.isnull())  # bos deger var mi diye kontrol eder
print(df.isnull().sum())  # her sutunda kac bos deger var

print(df.dropna())  # bos deger olan satiri siler
print(df.fillna(0))  # bos degeri 0 ile doldurur
