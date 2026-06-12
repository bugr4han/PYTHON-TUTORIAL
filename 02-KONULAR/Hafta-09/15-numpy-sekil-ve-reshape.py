# ------------------------------------------------------------
# 15) NUMPY SEKIL VE RESHAPE
# ------------------------------------------------------------

import numpy as np

dizi = np.array([1, 2, 3, 4, 5, 6])

print(dizi.shape)  # dizinin seklini gosterir

tablo = dizi.reshape(2, 3)  # 2 satir 3 sutun yapar
print(tablo)
print(tablo.shape)

geri = tablo.reshape(-1)  # tekrar tek boyutlu hale getirir
print(geri)
