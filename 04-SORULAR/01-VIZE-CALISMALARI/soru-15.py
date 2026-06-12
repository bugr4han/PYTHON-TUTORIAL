# 15. Rastgele (random kütüphanesi kullanarak) 10 sayı üreten ve 
# bu sayılardan yalnızca ÇİFT olanları ekrana yazdıran bir kod yazın.

import random

rnumbers = []
for i in range(0,10):
    rnumber = random.randint(1,100)
    rnumbers.append(rnumber)
print("Rastgele Sayılar: ", rnumbers)
for x in rnumbers:
    if x % 2 == 0:
        print(x, end=" ")