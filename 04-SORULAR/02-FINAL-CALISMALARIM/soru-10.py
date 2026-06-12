# ------------------------------------------------------------
# SORU 10 - NumPy ile Rastgele Not Analizi
# ------------------------------------------------------------
# NumPy kullanarak rastgele uretilen sinav notlari uzerinde analiz yapan bir
# program yaziniz.
#
# Istenenler:
# - 0 ile 100 arasinda 30 adet rastgele not uretiniz.
# - Notlarin ortalamasini, en yuksek ve en dusuk degerini bulunuz.
# - 50 ve uzeri not alan ogrencileri filtreleyiniz.
# - Gecen ogrenci sayisini ekrana yazdiriniz.
# - Sonuclari aciklayici metinlerle birlikte gosteriniz.

import numpy as np

notlar = np.random.randint(0, 101, 30)
gecenler = notlar[notlar >= 50]

print("Notlar:", notlar)
print("Ortalama:", np.mean(notlar))
print("En yuksek not:", np.max(notlar))
print("En dusuk not:", np.min(notlar))
print("Gecenlerin notlari:", gecenler)
print("Gecen ogrenci sayisi:", len(gecenler))
