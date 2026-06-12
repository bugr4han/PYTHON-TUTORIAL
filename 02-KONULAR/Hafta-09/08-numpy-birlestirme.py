# ------------------------------------------------------------
# 8) NUMPY BIRLESTIRME
# ------------------------------------------------------------

import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate((a, b)))  # iki diziyi yan yana ekler

tablo1 = np.array([[1, 2], [3, 4]])
tablo2 = np.array([[5, 6], [7, 8]])

print(np.concatenate((tablo1, tablo2), axis=0))  # satir olarak alt alta ekler
print(np.concatenate((tablo1, tablo2), axis=1))  # sutun olarak yan yana ekler
