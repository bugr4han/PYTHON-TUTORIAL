# 13. Bir sözlük (dictionary) oluşturun. İçine 3 ürün ve fiyatlarını ekleyin. 
# Ardından fiyatı en yüksek olan ürünü ekrana yazdırın.

myDict = {
    "Kitap": 25,
    "Telefon": 500,
    "Bilgisayar": 5000
}

higher = 0
for x,y in myDict.items():
    if y > higher:
        higher = y
        highest = x

print(highest, myDict[highest])

# or

highest = max(myDict, key=myDict.get)
print(highest, myDict[highest])