# ------------------------------------------------------------
# 2) PANDAS SERIES
# ------------------------------------------------------------

import pandas as pd

notlar = pd.Series([80, 90, 70])  # basit Series olusturma
print(notlar)

notlar = pd.Series([80, 90, 70], index=["Ali", "Ayse", "Mehmet"])  # isimli index verme
print(notlar)

print(notlar["Ali"])  # Ali'nin notunu getirir
print(notlar.mean())  # notlarin ortalamasini alir
print(notlar.max())  # en yuksek notu bulur
