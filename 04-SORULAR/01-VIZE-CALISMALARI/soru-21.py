list1 = [5,7,8,12,2,4,172,18,19,10]

def hesapla(listem):
    yeniListem = []
    elemanSayisi = len(listem)
    for x in listem:
        if x > elemanSayisi:
            yeniListem.append(x)
    
    return yeniListem

yeni = hesapla(list1)
print(f"Hesaplanmış Listem: {yeni}")
