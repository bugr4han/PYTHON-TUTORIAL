# ============================================================
# DEGISKENLER, VERI TIPLERI VE DONUSUMLER
# ============================================================

isim = "Zeynep"     # string
yas = 21            # int
ortalama = 87.5     # float 
ogrenci_mi = True   # boolean
print("Temel degiskenler:")
print("str   ->", type(isim))
print("int   ->", type(yas))
print("float ->", type(ortalama))
print("bool  ->", type(ogrenci_mi))

print("isim       ->", isim)
print("yas        ->", yas)
print("ortalama   ->", ortalama)
print("ogrenci_mi ->", ogrenci_mi)

print("\nToplu atama:")
x, y, z = 5, "Merhaba", 3.14
print("x =", x, "| y =", y, "| z =", z)

a = b = c = "Ayni deger"
print("a, b, c ->", a, b, c)

print("\nTip donusumu ornekleri:")
print("int('25')    ->", int("25"))
print("float('4.5') ->", float("4.5"))
print("str(2026)    ->", str(2026))
print("bool(0)      ->", bool(0))
