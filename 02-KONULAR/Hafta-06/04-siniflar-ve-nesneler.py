# ------------------------------------------------------------
# 4) SINIFLAR VE NESNELER
# ------------------------------------------------------------

print("Siniflar, gercek hayattaki varliklari kod icinde modellemek icin kullanilir.\n")


class Ogrenci:
    okul = "Konya Teknik"

    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas

    def kendini_tanit(self):
        print(f"{self.ad} - {self.yas} yasinda - {self.okul}")


ogrenci = Ogrenci("Ahmet", 19)

print("Nesne olusturma ve metot kullanimi:")
ogrenci.kendini_tanit()

print("\nNesne ozellikleri sonradan degistirilebilir:")
ogrenci.yas = 20
ogrenci.kendini_tanit()

print("\nBos sinif ornegi:")


class TaslakSinif:
    pass


print("TaslakSinif, pass ile bos bir sekilde tanimlandi.")