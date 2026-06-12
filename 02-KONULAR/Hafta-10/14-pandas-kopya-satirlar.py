# ------------------------------------------------------------
# 14) PANDAS KOPYA SATIRLAR
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({"ad": ["Ali", "Ayse", "Ali"], "not": [80, 90, 80]})

print(df.duplicated())  # tekrar eden satir var mi gosterir
print(df.drop_duplicates())  # tekrar eden satiri siler
