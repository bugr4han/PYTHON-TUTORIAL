# ------------------------------------------------------------
# 16) NUMPY ISTATISTIKSEL ISLEMLER
# ------------------------------------------------------------

import numpy as np

notlar = np.array([60, 70, 80, 90, 100])

print(np.mean(notlar))  # ortalama
print(np.median(notlar))  # ortadaki deger
print(np.min(notlar))  # en kucuk deger
print(np.max(notlar))  # en buyuk deger
print(np.sum(notlar))  # toplam
print(np.std(notlar))  # standart sapma
