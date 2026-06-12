# ------------------------------------------------------------
# 6) NUMPY KOPYA VE GORUNUM
# ------------------------------------------------------------

import numpy as np

dizi = np.array([10, 20, 30])

kopya = dizi.copy()  # ayri bir kopya olusturur
kopya[0] = 999  # sadece kopya degisir

print(dizi)
print(kopya)

gorunum = dizi.view()  # ayni veriye baska bir bakis gibi dusun
gorunum[0] = 555  # asil dizi de etkilenir

print(dizi)
print(gorunum)
