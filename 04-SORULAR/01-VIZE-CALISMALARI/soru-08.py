# 8. Kullanıcıdan bir cümle alın ve bu cümledeki en uzun kelimeyi ekrana yazdıran bir kod yazın.

cumle = input("Cümlenizi giriniz: ")
kelimeler = cumle.split(" ")
uzunluk = 0
index = 0

for i,x in enumerate(kelimeler):
    temp = len(x)
    if temp > uzunluk:
        uzunluk = temp
        index = i

print(f"en uzun kelime: {kelimeler[index]}")