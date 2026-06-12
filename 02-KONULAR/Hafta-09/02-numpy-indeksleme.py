# ------------------------------------------------------------
# 2) NUMPY INDEKSLEME
# ------------------------------------------------------------

import numpy as np

dizi = np.array([10, 20, 30, 40])  # tek boyutlu dizi

print(dizi[0])  # ilk eleman
print(dizi[1])  # ikinci eleman
print(dizi[-1])  # sondaki eleman

tablo = np.array([[10, 20, 30], [40, 50, 60]])  # 2 satir, 3 sutun

print(tablo[0])  # ilk satir
print(tablo[1])  # ikinci satir
print(tablo[0, 0])  # 1. satir 1. sutun
print(tablo[1, 2])  # 2. satir 3. sutun
