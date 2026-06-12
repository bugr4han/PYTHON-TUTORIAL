# ------------------------------------------------------------
# 9) NUMPY BOLME
# ------------------------------------------------------------

import numpy as np

dizi = np.array([1, 2, 3, 4, 5, 6])

parcalar = np.array_split(dizi, 3)  # diziyi 3 parcaya boler

print(parcalar)
print(parcalar[0])  # ilk parca
print(parcalar[1])  # ikinci parca
print(parcalar[2])  # ucuncu parca
