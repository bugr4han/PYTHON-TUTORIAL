# 3-) Araba adında bir üst sınıf (superclass) tanımlayınız.
# Bu sınıf: marka, model ve yil özelliklerine (attribute) sahip olmalıdır.
# bilgileri_yazdir() adında bir metot içermeli ve bu metot arabanın bilgilerini ekrana yazdırmalıdır.
# calistir() adında bir metot içermeli ve "Araç çalıştırılıyor..." mesajını vermelidir.
# DizelAraba, BenzinliAraba ve ElektrikliAraba adında üç adet alt sınıf (subclass) oluşturunuz. Bu sınıflar:
# Araba sınıfından türetilmelidir.
# calistir() metodunu override ederek her biri aşağıdaki gibi çıktılar vermelidir:
# DizelAraba → "Dizel motor çalıştı. Çok gürültülü çalışır."
# BenzinliAraba → "Benzinli motor çalıştı. Gürültülü çalışır."
# ElektrikliAraba → "Elektrikli motor çalıştı. Sessiz çalışır."

class Araba:
    def __init__(self, marka,model,yil):
        self.marka = marka
        self.model = model
        self.yil = yil

    def bilgileri_yazdir(self):
        print(f"Marka: {self.marka} - Model: {self.model} - Yıl: {self.yil}")

    def calistir(self):
        print("Araç Çalıştırılıyor...")

class DizelAraba(Araba):
    def calistir(self):
        print("Dizel motor çalıştı. Çok gürültülü çalışır.")


class BenzinliAraba(Araba):
    def calistir(self):
        print("Benzinli motor çalıştı. Gürültülü çalışır.")

class ElektrikliAraba(Araba):
    def __init__(self, marka, model, yil, kilometre):
        super().__init__(marka, model, yil)
        self.kilometre = kilometre

    def calistir(self):
        print("Elektrikli motor çalıştı. Sessiz çalışır.")
    
    def bilgileri_yazdir(self):
        super().bilgileri_yazdir()
        print(f"Elektri Arabanın Gidebileceği Max KM: {self.kilometre}")


araba = Araba("Fiat", "Egea", "2020")
dizel = DizelAraba("Fiat", "Doblo", "2020")
benzinli = BenzinliAraba("Porsche", "911", "2020")
elektrikli = ElektrikliAraba("Tesla", "Model 3", "2020", "450km")
print("--------------------------------------------------------")
araba.calistir()
araba.bilgileri_yazdir()
print("--------------------------------------------------------")
dizel.calistir()
dizel.bilgileri_yazdir()
print("--------------------------------------------------------")
benzinli.calistir()
benzinli.bilgileri_yazdir()
print("--------------------------------------------------------")
elektrikli.calistir()
elektrikli.bilgileri_yazdir()
print("--------------------------------------------------------")