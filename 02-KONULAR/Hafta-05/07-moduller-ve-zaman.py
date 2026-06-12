# ------------------------------------------------------------
# 7) MODULLER, RANDOM VE ZAMAN
# ------------------------------------------------------------

import datetime
import locale
import math
import random
import time

print("Moduller, hazir araclari kodumuza eklememizi saglar.\n")

print("math modulu ornekleri:")
print("math.sqrt(25)        ->", math.sqrt(25))
print("math.factorial(5)    ->", math.factorial(5))

print("\nrandom modulu ornegi:")
print("random.randint(1, 6) ->", random.randint(1, 6))

su_an = datetime.datetime.now()

print("\ndatetime ve time ornekleri:")
print("datetime.now()       ->", su_an)
print("strftime('%d/%m/%Y') ->", su_an.strftime("%d/%m/%Y"))
print("time.time()          ->", time.time())
print("time.ctime()         ->", time.ctime())

print("\nlocale ayari:")
try:
    locale.setlocale(locale.LC_ALL, "")
    print("Sistemdeki yerel ayar basariyla kullanildi.")
except locale.Error:
    print("locale ayari bu sistemde degistirilemedi.")