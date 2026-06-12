# ============================================================
# KIMLIK OPERATORLERI
# ============================================================

liste1 = [1, 2, 3]
liste2 = [1, 2, 3]
liste3 = liste1

print("liste1 == liste2    ->", liste1 == liste2)  # Değerleri aynı mı diye kontrol eder
print("liste1 is liste2    ->", liste1 is liste2)  # Aynı nesne mi diye kontrol eder
print("liste1 is liste3    ->", liste1 is liste3)  # liste3, liste1'i gösterdiği için True olur
print("liste1 is not liste2 ->", liste1 is not liste2)  # Aynı nesne olmadıkları için True olur

deger = None  # deger değişkenine None atanır
print("\nNone kontrolunde genelde 'is' kullanilir:")  # None kontrolüyle ilgili açıklama yazdırır
print("deger is None ->", deger is None)  # deger gerçekten None mı diye kontrol eder
