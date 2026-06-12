# ------------------------------------------------------------
# 3) TUPLE'LAR
# ------------------------------------------------------------

print("Tuple, birden fazla veriyi bir arada tutar.")
print("Listeye benzer, ancak en onemli farki degistirilemez olmasidir. item eklenemez!\n")

sehirler = ("Ankara", "Konya", "Istanbul", "Konya")

print("Tuple:", sehirler)
print("Uzunluk:", len(sehirler))
print("1. indeksdeki eleman:", sehirler[1])
print("1 ile 3 arasindaki elemanlar:", sehirler[1:3])

print("\nTuple'larda ayni eleman birden fazla kez bulunabilir.")
print("Ornek tuple icinde 'Konya' iki kez yer aliyor.")

# Tek elemanli tuple tanimlama
tek_elemanli = ("Konya",)
print("\nTek elemanli tuple:", tek_elemanli)
print("Veri tipi:", type(tek_elemanli))

print("\nNot: Tek elemanli tuple tanimlarken virgul kullanmak zorunludur.")

# Unpacking
meyveler = ("Elma", "Armut", "Muz")
meyve1, meyve2, meyve3 = meyveler

print("\nUnpacking ornegi:")
print("1. meyve:", meyve1)
print("2. meyve:", meyve2)
print("3. meyve:", meyve3)

# Yildizli unpacking
baskent, *digerleri = ("Ankara", "Istanbul", "Izmir", "Bursa")

print("\nYildizli unpacking:")
print("Ilk eleman:", baskent)
print("Geri kalanlar:", digerleri)

print("\nOzet:")
print("- Tuple siralidir.")
print("- Indeksleme ve dilimleme yapilabilir.")
print("- Degistirilemez.")
print("- Hafizada daha guvenli ve sabit veri tutmak icin kullanilir.")