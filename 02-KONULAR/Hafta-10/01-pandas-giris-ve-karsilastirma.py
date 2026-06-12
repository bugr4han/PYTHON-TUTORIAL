# ------------------------------------------------------------
# 1) PANDAS GIRIS VE KARSILASTIRMA
# ------------------------------------------------------------

import numpy as np
import pandas as pd

liste = [70, 80, 90]  # normal Python listesi, sadece veri tutar
print(liste)

numpy_dizisi = np.array([70, 80, 90])  # NumPy dizisi, sayisal islem icin pratik
print(numpy_dizisi + 10)  # her nota 10 ekler

seri = pd.Series([70, 80, 90])  # Pandas Series, tek sutun gibi dusun
print(seri)

tablo = pd.DataFrame({"ad": ["Ali", "Ayse"], "not": [80, 90]})  # DataFrame, tablo gibi
print(tablo)
