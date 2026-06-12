# ------------------------------------------------------------
# SORU 13 - Pandas ile Gruplama ve Ozetleme
# ------------------------------------------------------------
# Departmanlara gore calisan maaslarini analiz eden bir Pandas programi
# yaziniz.
#
# Istenenler:
# - Ad, departman ve maas sutunlarindan olusan bir DataFrame olusturunuz.
# - Departmanlara gore maas toplamlarini hesaplayiniz.
# - Departmanlara gore ortalama maaslari hesaplayiniz.
# - En yuksek ortalama maasa sahip departmani bulunuz.
# - groupby(), sum(), mean() ve sort_values() fonksiyonlarini kullaniniz.

import pandas as pd

df = pd.DataFrame({
    "ad": ["Ali", "Ayse", "Can", "Ece"],
    "departman": ["Yazilim", "Yazilim", "Muhasebe", "Muhasebe"],
    "maas": [40000, 50000, 30000, 35000]
})

toplamlar = df.groupby("departman")["maas"].sum()
ortalamalar = df.groupby("departman")["maas"].mean().sort_values(ascending=False)

print("Maas toplamlari:\n", toplamlar)
print("Maas ortalamalari:\n", ortalamalar)
print("En yuksek ortalamali departman:", ortalamalar.index[0])
