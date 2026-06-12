# ------------------------------------------------------------
# 4) KUMELER
# ------------------------------------------------------------

print("Kumeler, birden fazla veriyi tutar.")
print("Ancak listelerden farkli olarak ayni elemani birden fazla kez saklamaz.")
print("Ayrica kumeler sirasiz bir yapidadir.\n")

kume = {"Ankara", "Konya", "Istanbul", "Konya"}

print("Kume:", kume)
print("'Bursa' var mi? ->", "Bursa" in kume)

print("\nNot: 'Konya' iki kez yazilsa da kumede sadece bir kez tutulur.")

# Eleman ekleme
kume.add("Izmir")
kume.update(["Adana", "Mersin"])

print("\nEkleme sonrasi kume:", kume)

# Kume islemleri
A = {"Ankara", "Konya", "Istanbul"}
B = {"Bursa", "Izmir", "Konya"}

print("\nKume islemleri:")
print("Birlesim        ->", A.union(B))
print("Kesisim         ->", A.intersection(B))
print("Simetrik fark   ->", A.symmetric_difference(B))

print("\nAciklama:")
print("- Birlesim: Iki kumedeki tum benzersiz elemanlari bir araya getirir.")
print("- Kesisim: Iki kumede ortak olan elemanlari verir.")
print("- Simetrik fark: Sadece birinde bulunan elemanlari verir.")

# Eleman silme
kume.discard("Mersin")   # Eleman varsa siler, yoksa hata vermez
silinen = kume.pop()     # Rastgele bir eleman siler

print("\nSilme islemleri:")
print("pop() ile silinen eleman:", silinen)
print("Guncel kume:", kume)

print("\nOzet:")
print("- Kumeler benzersiz eleman tutar.")
print("- Sirasizdir, bu yuzden indeksleme yapilmaz.")
print("- Kume islemleri matematiksel islemler icin cok kullanislidir.")