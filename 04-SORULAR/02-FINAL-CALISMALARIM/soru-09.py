# ------------------------------------------------------------
# SORU 09 - NumPy Dizi Olusturma ve Dilimleme
# ------------------------------------------------------------
# NumPy kullanarak bir dizi olusturunuz ve bu dizi uzerinde indeksleme ile
# dilimleme islemleri yapiniz.
#
# Istenenler:
# - 1'den 20'ye kadar sayilardan olusan bir NumPy dizisi olusturunuz.
# - Dizinin ilk 5 elemanini ekrana yazdiriniz.
# - Dizinin son 5 elemanini ekrana yazdiriniz.
# - Dizideki cift sayilari filtreleyiniz.
# - Dizinin elemanlarini 4 satir ve 5 sutun olacak sekilde reshape ediniz.

import numpy as np

dizi = np.arange(1, 21)

print("Ilk 5 eleman:", dizi[:5])
print("Son 5 eleman:", dizi[-5:])
print("Cift sayilar:", dizi[dizi % 2 == 0])
print("Yeni sekil:\n", dizi.reshape(4, 5))
