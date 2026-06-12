# ------------------------------------------------------------
# 9) PANDAS CSV OKUMA YAZMA
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse"], "not": [80, 90]})

df.to_csv("ogrenciler.csv", index=False)  # tabloyu csv dosyasina yazar

okunan = pd.read_csv("ogrenciler.csv")  # csv dosyasini geri okur
print(okunan)
