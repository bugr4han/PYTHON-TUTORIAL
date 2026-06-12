# ------------------------------------------------------------
# 10) PANDAS JSON VE SOZLUK
# ------------------------------------------------------------

import pandas as pd
from io import StringIO

sozluk = {"ad": ["Ali", "Ayse"], "not": [80, 90]}  # sozluk yapisi
df = pd.DataFrame(sozluk)  # sozlukten DataFrame olusturur
print(df)

json_metin = df.to_json()  # DataFrame'i JSON metnine cevirir
print(json_metin)

geri = pd.read_json(StringIO(json_metin))  # JSON metnini tekrar DataFrame yapar
print(geri)
