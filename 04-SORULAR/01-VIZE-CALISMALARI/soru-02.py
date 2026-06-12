# 2. 1 ile 100 arasında rastgele tutulan sayıyı tahmin edin ve kaçıncı tahminde bulunduğunuzu yazdırın.

import random
rastgeleSayi = random.randint(1,100)
denemeSayisi = 0
while True:
    tahmin = int(input("Sayı Tahmininizi Giriniz: "))
    denemeSayisi += 1
    if tahmin < rastgeleSayi:
        print("Daha yüksek bir sayı girin!")
    elif tahmin > rastgeleSayi:
        print("Daha düşük bir sayı girin!")
    else:
        print(f"Tebrikler Doğru bildiniz! Deneme Sayısı: {denemeSayisi}")
        break