# ------------------------------------------------------------
# 3) RETURN, PASS, RECURSION VE LAMBDA
# ------------------------------------------------------------

print("Fonksiyonlar sonuc dondurebilir, gecici olarak bos birakilabilir veya kendini tekrar cagirabilir.\n")


def kdv_hesapla(fiyat):
    return fiyat * 1.20


def daha_sonra_yazilacak():
    pass


def faktoriyel(sayi):
    if sayi <= 1:
        return 1
    return sayi * faktoriyel(sayi - 1)


karesini_al = lambda x: x * x
carpan_fabrikasi = lambda katsayi: (lambda x: x * katsayi)

ikiyle_carp = carpan_fabrikasi(2)

print("kdv_hesapla(100) ->", kdv_hesapla(100))
print("faktoriyel(5)    ->", faktoriyel(5))
print("karesini_al(6)   ->", karesini_al(6))
print("ikiyle_carp(9)   ->", ikiyle_carp(9))