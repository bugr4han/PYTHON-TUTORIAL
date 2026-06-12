# 6. Kullanıcının girdiği bir metindeki sesli harflerin sayısını bulan bir fonksiyon yazın.
vowels = ["a", "e", "i", "o", "u"]
metin = input("Metin giriniz: ")
counter = 0
for x in metin:
    if x in vowels:
        counter += 1
print(f"Sesli Harf Sayısı: {counter}")