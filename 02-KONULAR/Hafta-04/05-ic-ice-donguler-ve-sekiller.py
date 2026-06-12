# ------------------------------------------------------------
# 5) IC ICE DONGULER VE DONGU KONTROL YAPILARI
# ------------------------------------------------------------

print("Bir dongunun icinde baska bir dongu kullanilabilir.")
print("Bu yapiya ic ice dongu denir.\n")

# -------------------------
# IC ICE DONGU ORNEGI
# -------------------------
renkler = ["Kirmizi", "Mavi"]
araclar = ["Araba", "Motor"]

print("Ic ice dongu ornegi:")
for renk in renkler:
    for arac in araclar:
        print(renk, arac)

# -------------------------
# YILDIZLARLA UCGEN YAPIMI
# -------------------------
print("\nYildizlarla ucgen yapimi:")
for i in range(1, 6):
    print("*" * i)

print("\nTers yonde ucgen yapimi:")
for i in range(5, 0, -1):
    print(" " * (i - 1) + "*" * (6 - i))

# -------------------------
# BREAK KULLANIMI
# -------------------------
print("\nbreak deyimi ile dongu durdurma:")
for x in "Konya":
    if x == "y":
        break
    print(x)

print("break kullanildiginda kosul saglaninca dongu tamamen biter.")

# -------------------------
# CONTINUE KULLANIMI
# -------------------------
print("\ncontinue deyimi ile bir adimi atlama:")
for x in "Konya":
    if x == "y":
        continue
    print(x)

print("continue kullanildiginda sadece o tur atlanir, dongu devam eder.")

# -------------------------
# ELSE KULLANIMI
# -------------------------
print("\nDongude else kullanimi:")
for x in range(6):
    print(x)
else:
    print("Dongu Sonu!")

print("\nEger dongu break ile biterse else blogu calismaz:")
for x in range(6):
    if x == 3:
        break
    print(x)
else:
    print("Dongu Sonu!")

# -------------------------
# PASS KULLANIMI
# -------------------------
print("\npass kullanimi:")
for x in [0, 1, 2]:
    pass

print("pass, dongu veya kosul blogunu bos birakmak icin kullanilir.")

# -------------------------
# LIST COMPREHENSION
# -------------------------
list1 = ["A", "B", "C"]

print("\nKisa kullanim ornegi:")
print([x for x in list1])

list3 = [x for x in list1]
print(list3)

# -------------------------
# IC ICE KISA KULLANIM
# -------------------------
list2 = [1, 2, 3]

print("\nIc ice kisa kullanim ornegi:")
print([(x, y) for x in list1 for y in list2])

list4 = [(x, y) for x in list1 for y in list2]
print(list4)