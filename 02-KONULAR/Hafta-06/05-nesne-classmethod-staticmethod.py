# ------------------------------------------------------------
# 5) NESNE METODU, CLASSMETHOD VE STATICMETHOD
# ------------------------------------------------------------

print("Siniflar icinde farkli gorevlere sahip metot turleri vardir.\n")
print("Bunlar en cok nesne metodu, classmethod ve staticmethod olarak karsimiza cikar.\n")


class OgrYonetim:
    okul_adi = "Konya Teknik"
    isim_havuzu = []

    def __init__(self, isim):
        self.isim = isim
        self.__class__.isim_havuzu.append(isim)

    # NESNE METODU
    def kendini_tanit(self):
        print(f"Nesne metodu -> Benim adim {self.isim}, okulum {self.okul_adi}")

    # CLASSMETHOD
    @classmethod
    def kayitlari_goster(cls):
        print(f"Classmethod -> Tum kayitlar: {cls.isim_havuzu}")

    @classmethod
    def hazir_ogrenci(cls):
        return cls("Hazir Ogrenci")

    # STATICMETHOD
    @staticmethod
    def kare_al(sayi):
        return sayi * sayi


ogr1 = OgrYonetim("Ali")
ogr2 = OgrYonetim("Ayse")
ogr3 = OgrYonetim.hazir_ogrenci()

print("1) Nesne metodu ornegi:")
ogr1.kendini_tanit()
ogr2.kendini_tanit()

print("\n2) Classmethod ornegi:")
OgrYonetim.kayitlari_goster()

print("\n3) Classmethod ile nesne olusturma:")
ogr3.kendini_tanit()

print("\n4) Staticmethod ornegi:")
print("6'nin karesi:", OgrYonetim.kare_al(6))

print("\nAciklama:")
print("- self, nesnenin kendisini temsil eder.")
print("- cls, sinifin kendisini temsil eder.")
print("- staticmethod ise ne self ne de cls kullanir.")
print("- Nesne metodu: Nesneye ozel bilgiyle calisir.")
print("- Classmethod: Sinifin ortak verileriyle calisir.")
print("- Staticmethod: Siniftan bagimsiz yardimci isler icin kullanilir.")