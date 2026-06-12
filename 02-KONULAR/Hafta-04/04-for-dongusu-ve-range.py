# ------------------------------------------------------------
# 4) FOR DONGUSU VE RANGE
# ------------------------------------------------------------

print("for dongusu, liste, string ve benzeri veri yapilarinin uzerinde gezmek icin kullanilir.\n")

print("Liste uzerinde gezinme:")
for sehir in ["Ankara", "Konya", "Istanbul"]:
    print("Sehir:", sehir)

print("\nString uzerinde gezinme:")
for harf in "Konya":
    print("Harf:", harf)

print("\nrange() ornekleri:")
for x in range(5):
    print(x, end=" ")
print()
for x in range(2, 10, 2):
    print(x, end=" ")

print("\n")
print("continue ornegi:")
for x in range(3):
    if x == 1:
        continue
    print("Adim:", x)