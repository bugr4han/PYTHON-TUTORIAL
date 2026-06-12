# 9. Basit bir "Hesap Makinesi" sınıfı (class) oluşturun. Toplama, çıkarma, çarpma ve bölme işlemi metotları içersin.

class HesapMakinesi:
    def topla(self, a, b):
        return a+b
    def cikar(self, a, b):
        return a-b
    def carp(self, a, b):
        return a*b
    def bol(self, a, b):
        if b != 0:
            return a/b

hm = HesapMakinesi()

print(hm.topla(5,3))