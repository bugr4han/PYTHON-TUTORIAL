# 11. 1'den 50'ye kadar olan tüm asal sayıları tespit edip ekrana yazdıran bir program yapın.

for sayi in range(2, 51):
    asal_mi = True
    for i in range(2, sayi):
        if sayi % i == 0:
            asal_mi = False
            break
    if asal_mi:
        print(sayi, end=" ")