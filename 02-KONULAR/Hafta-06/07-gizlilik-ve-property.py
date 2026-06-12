# GIZLILIK VE PROPERTY
# __yas gibi cift alt cizgili alanlara disaridan direkt erisilemez.
# Python bunu gizlemek icin ismi degistirir:
# __yas  ->  _Insan__yas
#
# Yani:
# kisi.__yas           -> HATA
# kisi._Insan__yas     -> CALISIR
#
# Dikkat:
# Insan._Insan.__yas diye bir kullanim YANLISTIR.
# Dogrusu nesne uzerinden:
# kisi._Insan__yas


class Insan:
    def __init__(self, ad, yas):
        self.ad = ad
        self.__yas = yas

    def yasi_goster(self):
        return self.__yas

    @property
    def dogum_yili(self):
        return 2025 - self.__yas


kisi = Insan("Ahmet", 20)

print("Acik bilgi                ->", kisi.ad)
print("Metot ile gizli bilgi     ->", kisi.yasi_goster())
print("Property ile bilgi        ->", kisi.dogum_yili)

# print(kisi.__yas)
# HATA:
# AttributeError alirsin
# Cunku Python __yas ismini direkt bu sekilde saklamaz

print("Python'in degistirdigi ad ->", kisi._Insan__yas)

print("\n__dict__ icine bakarsak:")
print(kisi.__dict__)
# Burada sunu gorursun:
# {'ad': 'Ahmet', '_Insan__yas': 20}

print("\nKULLANIM OZETI")
print("kisi.__yas        -> hata")
print("kisi._Insan__yas  -> calisir")
print("kisi.yasi_goster() -> en dogru kullanim")
print("kisi.dogum_yili    -> @property oldugu icin parantezsiz kullanilir")

# print(kisi.dogum_yili())
# HATA:
# Cunku property metod gibi degil, degisken gibi kullanilir