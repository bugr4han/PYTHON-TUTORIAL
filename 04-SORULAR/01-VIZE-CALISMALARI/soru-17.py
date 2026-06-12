# Soruda verilmiş dizideki sayıların 10 dan büyük olaylarını yazdıran fonksiyon kodunu
# --------------------------------------------
dizi = [5, 17, 8, 23, 1, 14, 9, 31, 6]
# --------------------------------------------
def fonksiyon1(dizi):
    for x in dizi:
        if x > 10: print(x)

fonksiyon1(dizi)
# --------------------------------------------
def kontrol(sayi):
    if(sayi > 10):
        print(sayi)

for sayi in dizi:
    kontrol(sayi)
# --------------------------------------------