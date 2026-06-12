# ------------------------------------------------------------
# SORU 12 - Pandas ile Bos Deger Temizleme
# ------------------------------------------------------------
# Bos degerler iceren bir Pandas DataFrame uzerinde veri temizleme islemleri
# yapiniz.
#
# Istenenler:
# - En az bir sutununda NaN deger bulunan bir DataFrame olusturunuz.
# - Hangi sutunlarda kac tane bos deger oldugunu bulunuz.
# - Sayisal bir sutundaki bos degerleri o sutunun ortalamasi ile doldurunuz.
# - Bos deger temizlenmeden onceki ve sonraki DataFrame'i ekrana yazdiriniz.
# - isnull(), sum() ve fillna() fonksiyonlari kullanilsin.

import numpy as np
import pandas as pd

df = pd.DataFrame({
    "ad": ["Ali", "Ayse", "Can"],
    "not": [70, np.nan, 90]
})

print("Once:\n", df)
print("Bos deger sayilari:\n", df.isnull().sum())

ortalama = df["not"].mean()
df["not"] = df["not"].fillna(ortalama)

print("Sonra:\n", df)
