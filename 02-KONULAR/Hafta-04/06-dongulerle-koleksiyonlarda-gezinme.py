# ------------------------------------------------------------
# 6) DONGULERLE KOLEKSIYONLARDA GEZINME
# ------------------------------------------------------------

print("Donguler sayesinde listeler ve sozlukler gibi koleksiyonlarin tum elemanlarina ulasabiliriz.\n")

liste = ["Python", "Java", "Go"]

print("Liste uzerinde gezinme:")
for dil in liste:
    print("Dil:", dil)

sozluk = {"Konya": "42", "Ankara": "06"}

print("\nSozluk uzerinde gezinme:")
for sehir, plaka in sozluk.items():
    print(f"{sehir} -> {plaka}")

print("\nOzet:")
print("- Liste uzerinde gezinirken dogrudan elemanlara ulasiriz.")
print("- Sozlukte items() kullanildiginda anahtar ve deger birlikte alinabilir.")