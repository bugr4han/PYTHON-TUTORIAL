# ------------------------------------------------------------
# 7) PANDAS GRUPLAMA
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame(
    {
        "sinif": ["A", "A", "B", "B"],
        "ad": ["Ali", "Ayse", "Mehmet", "Zeynep"],
        "not": [80, 90, 70, 100],
    }
)

print(df.groupby("sinif")["not"].mean())  # siniflara gore not ortalamasi
print(df.groupby("sinif")["not"].max())  # her siniftaki en yuksek not
