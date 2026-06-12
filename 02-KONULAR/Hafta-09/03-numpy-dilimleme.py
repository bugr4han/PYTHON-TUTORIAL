# ------------------------------------------------------------
# 3) NUMPY DILIMLEME
# ------------------------------------------------------------

import numpy as np

dizi = np.array([10, 20, 30, 40, 50, 60])

print(dizi[1:4])  # 1. indeksten 4'e kadar alir, 4 dahil degil
print(dizi[:3])  # bastan 3. indekse kadar alir
print(dizi[3:])  # 3. indeksten sona kadar alir
print(dizi[::2])  # ikiser ikiser gider

tablo = np.array([[10, 20, 30], [40, 50, 60]])

print(tablo[0, 1:3])  # ilk satirdan 20 ve 30'u alir
print(tablo[:, 0])  # tum satirlardan ilk sutunu alir
