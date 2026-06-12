# ------------------------------------------------------------
# 10) NUMPY ARAMA
# ------------------------------------------------------------

import numpy as np

dizi = np.array([10, 20, 30, 20, 40])

sonuc = np.where(dizi == 20)  # 20 olan elemanlarin indekslerini bulur
print(sonuc)

buyukler = np.where(dizi > 25)  # 25'ten buyuk olanlarin indekslerini bulur
print(buyukler)

print(dizi[buyukler])  # bulunan indekslerdeki degerleri yazdirir
