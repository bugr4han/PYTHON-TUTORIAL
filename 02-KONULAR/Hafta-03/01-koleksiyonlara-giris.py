# ------------------------------------------------------------
# KOLEKSIYONLARA GIRIS
# ------------------------------------------------------------

print("Python'da birden fazla veriyi bir arada tutmak icin koleksiyonlar kullanilir.\n")

# 4 temel koleksiyon turu
liste = ["elma", "armut", "muz"]
demet = ("elma", "armut", "muz")
kume = {"elma", "armut", "muz", "elma"}
sozluk = {"ad": "Zeynep", "yas": 22}

print("list  ->", liste)
print("tuple ->", demet)
print("set   ->", kume)
print("dict  ->", sozluk)

print("\nKoleksiyonlarin Ozellikleri:")
print("- list  : Siralidir ve degistirilebilir.")
print("- tuple : Siralidir ama degistirilemez.")
print("- set   : Ayni elemani birden fazla tutmaz, sadece benzersiz veriler saklar.")
print("- dict  : Verileri anahtar-deger mantigi ile saklar.")

print("\nTemel Islemler:")

# Listede degisiklik yapilabilir
liste.append("cilek")
liste[0] = "Elma"
print("Liste  ->", liste)

# Kumeye yeni eleman eklenebilir
kume.add("kivi")
print("Kume   ->", kume)

# Sozlukte deger guncellenebilir ve yeni anahtar eklenebilir
sozluk["yas"] = 23
sozluk["sehir"] = "Izmir"
print("Sozluk ->", sozluk)

print("\nNot: Tuple (demet) degistirilemez. Bu, onu listeden ayiran en temel ozelliktir.")