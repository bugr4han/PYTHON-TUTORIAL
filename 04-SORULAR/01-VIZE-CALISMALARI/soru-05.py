# 5. T.C. kimlik numarasını alan bir fonksiyon yazın. Bu fonksiyonla 3x3’lük bir matris oluşturun.
# Son iki rakam büyükse sütundaki en büyük elemanın indis değerini
# Değilse satırdaki en küçük elemanın indis değerini yazdırın.

def kimlik():
    tc = input("TC Kimlik Numaranızı Giriniz: ")
    if len(tc) == 11:
        return tc
    else:
        print("Hata kimlik 11 haneli olması gerekir!") 