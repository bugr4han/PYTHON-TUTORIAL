# ------------------------------------------------------------
# 5) NUMPY TIP DONUSUMU
# ------------------------------------------------------------

import numpy as np

dizi = np.array([1.2, 2.8, 3.5])  # float degerler

tam_sayi = dizi.astype(int)  # float degerleri int yapar
metin = dizi.astype(str)  # sayilari metne cevirir

print(dizi)
print(tam_sayi)
print(metin)

print(tam_sayi.dtype)  # int tipine donustu
print(metin.dtype)  # string tipine donustu
