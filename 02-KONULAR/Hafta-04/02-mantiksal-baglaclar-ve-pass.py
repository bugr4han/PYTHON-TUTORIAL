# ------------------------------------------------------------
# 2) MANTIKSAL BAGLACLAR VE PASS
# ------------------------------------------------------------

print("Mantiksal baglaclar, birden fazla kosulu birlikte kontrol etmemizi saglar.\n")

a = 200
b = 33
c = 500

print("and baglaci ornegi:")
if a > b and c > a:
    print("Iki kosul da dogrudur.")

print("\nIc ice kosul ornegi:")
x = 41

if x > 10:
    print("10'dan buyuk")
    if x > 20:
        print("20'den de buyuk")
        if x > 40:
            print("40'tan da buyuk")

print("\npass ifadesi ornegi:")
if b > a:
    pass

print("pass, kod yaziminda yer tutucu olarak kullanilir.")

print("\nOzet:")
print("- and: Tum kosullar dogruysa sonuc dogru olur.")
print("- or: Kosullardan biri dogruysa sonuc dogru olur.")
print("- not: Sonucu tersine cevirir.")
print("- pass: Hata vermeden bos bir kod blogu birakmayi saglar.")