# ------------------------------------------------------------
# 4) NUMPY VERI TIPLERI
# ------------------------------------------------------------

import numpy as np

sayilar = np.array([1, 2, 3])  # tam sayilardan dizi
ondaliklar = np.array([1.5, 2.5, 3.5])  # ondalikli sayilardan dizi
metinler = np.array(["Ali", "Ayse"])  # metinlerden dizi

print(sayilar.dtype)  # int gibi veri tipini gosterir
print(ondaliklar.dtype)  # float gibi veri tipini gosterir
print(metinler.dtype)  # string veri tipini gosterir

yeni = np.array([1, 2, 3], dtype="float")  # diziyi float tipinde olusturur
print(yeni)
print(yeni.dtype)
