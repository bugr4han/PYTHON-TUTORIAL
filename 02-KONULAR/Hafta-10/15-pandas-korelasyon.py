# ------------------------------------------------------------
# 15) PANDAS KORELASYON
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame(
    {
        "ders_calisma": [1, 2, 3, 4],
        "not": [50, 60, 80, 90],
    }
)

print(df.corr())  # sayisal sutunlar arasindaki iliskiyi gosterir
