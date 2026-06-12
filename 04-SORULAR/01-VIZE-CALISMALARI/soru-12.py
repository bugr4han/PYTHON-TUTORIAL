# 12. Kullanıcının girdiği bir kelimenin "palindrom" (tersinden de aynı okunan) olup olmadığını kontrol eden bir kod yazın.

cumle = input("Gir: ")
if cumle == cumle[::-1]: print("palindrome")
else: print("palindrome deil")