# ------------------------------------------------------------
# 7) NUMPY YINELEME
# ------------------------------------------------------------

import numpy as np

dizi = np.array([10, 20, 30])

for sayi in dizi:  # dizinin elemanlarini tek tek gezer
    print(sayi)

tablo = np.array([[1, 2, 3], [4, 5, 6]])

for satir in tablo:  # 2 boyutlu dizide once satirlar gelir
    print(satir)

for sayi in tablo.flat:  # tum elemanlari duz sekilde gezer
    print(sayi)
