# ------------------------------------------------------------
# 14) NUMPY RASTGELE
# ------------------------------------------------------------

import numpy as np

print(np.random.randint(1, 10))  # 1 ile 10 arasinda rastgele tam sayi, 10 dahil degil
print(np.random.randint(1, 10, size=5))  # 5 tane rastgele tam sayi
print(np.random.rand(3))  # 0 ile 1 arasinda 3 tane rastgele sayi

secenekler = np.array(["Ali", "Ayse", "Mehmet"])
print(np.random.choice(secenekler))  # diziden rastgele bir eleman secer
