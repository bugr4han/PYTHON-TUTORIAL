# ------------------------------------------------------------
# 13) PANDAS HATALI VERILER
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, 900, 70]})

print(df)

df.loc[df["not"] > 100, "not"] = 100  # 100'den buyuk notlari 100 yapar

print(df)
