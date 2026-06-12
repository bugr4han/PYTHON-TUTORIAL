# ------------------------------------------------------------
# 3) WHILE DONGUSU
# ------------------------------------------------------------

print("while dongusu, kosul dogru oldugu surece calismaya devam eder.\n")

sayac = 1

print("Temel while ornegi:")
while sayac < 6:
    print("sayac:", sayac)
    sayac += 1

print("\nbreak kullanimi:")
i = 1
while i < 6:
    if i == 3:
        break
    print("break oncesi:", i)
    i += 1

print("\ncontinue ve else kullanimi:")
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print("continue sonrasi:", i)
else:
    print("while dongusu normal sekilde tamamlandi.")

print("\nOzet:")
print("- while: Kosul dogru oldugu surece tekrar eder.")
print("- break: Donguyu tamamen sonlandirir.")
print("- continue: O adimi atlayip sonraki tura gecer.")
print("- else: Dongu break ile bitmezse calisir.")