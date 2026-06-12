# ------------------------------------------------------------
# 1) NUMPY DIZILERI
# ------------------------------------------------------------

import numpy as np  # numpy kutuphanesini np kisa adi ile kullaniyoruz

liste = [1, 2, 3]  # normal Python listesi
dizi = np.array([1, 2, 3])  # NumPy dizisi olusturma

print(liste * 2)  # listeyi 2 kere tekrarlar
print(dizi * 2)  # her elemani 2 ile carpar

tek_deger = np.array(10)  # 0 boyutlu dizi, tek deger gibi dusun
bir_boyut = np.array([1, 2, 3])  # 1 boyutlu dizi, normal liste gibi
iki_boyut = np.array([[1, 2, 3], [4, 5, 6]])  # 2 boyutlu dizi, tablo gibi

print(tek_deger)
print(bir_boyut)
print(iki_boyut)

print(bir_boyut.ndim)  # dizinin kac boyutlu oldugunu soyler
print(iki_boyut.shape)  # satir ve sutun sayisini soyler
