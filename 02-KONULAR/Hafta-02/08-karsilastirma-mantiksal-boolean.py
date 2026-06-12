# ============================================================
# KARSILASTIRMA, MANTIKSAL VE BOOLEAN YAPILAR
# ============================================================

a = 7
b = 10

print("Karsilastirma operatorleri:")
print("a =", a, "| b =", b, "\n")
print("a == b ->", a == b)
print("a != b ->", a != b)
print("a > b  ->", a > b)
print("a < b  ->", a < b)
print("a >= b ->", a >= b)
print("a <= b ->", a <= b)

yas = 20
ogrenci = True

print("\nMantiksal operatorler:")
print("(yas >= 18) and ogrenci ->", (yas >= 18) and ogrenci)
print("(yas < 18) or ogrenci   ->", (yas < 18) or ogrenci)
print("ogrenci degil           ->", not ogrenci)

print("\nBoolean donusumleri:")  # Boş bir satır bırakıp başlık yazdırır
print("bool(1)   ->", bool(1))  # 1, sıfır olmadığı için True olur
print("bool(0)   ->", bool(0))  # 0 olduğu için False olur
print("bool('')  ->", bool(""))  # Boş string olduğu için False olur
print("bool('a') ->", bool("a"))  # Boş olmayan string olduğu için True olur
print("bool([])  ->", bool([]))  # Boş liste olduğu için False olur
print("bool([1]) ->", bool([1]))  # İçinde eleman olan liste True olur
