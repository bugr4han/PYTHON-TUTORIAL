# ------------------------------------------------------------
# 12) NUMPY FILTRELEME
# ------------------------------------------------------------

import numpy as np

dizi = np.array([10, 20, 30, 40, 50])

kosul = dizi > 25  # 25'ten buyuk mu diye her elemana bakar
print(kosul)

print(dizi[kosul])  # kosulu True olan elemanlari getirir
print(dizi[dizi % 20 == 0])  # 20'ye tam bolunenleri getirir
