# 3-) Calisan adında bir üst sınıf (superclass) tanımlayınız.
# Bu sınıf: ad, soyad ve maas özelliklerine (attribute) sahip olmalıdır.
# bilgileri_yazdir() adında bir metot içermeli ve çalışanın ad, soyad ve maaş bilgisini ekrana yazdırmalıdır.
# zam_yap() adında bir metot içermeli ve maaşa %10 zam uygulamalıdır.
# Yazilimci, Muhasebeci ve Yonetici adında üç adet alt sınıf (subclass) oluşturunuz.
# Bu sınıflar Calisan sınıfından türetilmelidir.
# Her alt sınıf kendi zam_yap() metodunu override etmelidir:
# Yazilimci → maaşa %20 zam yapmalıdır.
# Muhasebeci → maaşa %15 zam yapmalıdır.
# Yonetici → maaşa %25 zam yapmalıdır.
# Ayrıca her alt sınıfta gorev_tanimi() adında bir metot oluşturunuz.
# Bu metot sınıfa göre farklı bir çıktı vermelidir.
# Son olarak her sınıftan bir nesne oluşturup:
# 1. bilgileri_yazdir()
# 2. gorev_tanimi()
# 3. zam_yap()
# 4. tekrar bilgileri_yazdir()
# metotlarını çağırınız.

class Calisan:
    def __init__(self, ad, soyad, maas):
        self.ad = ad
        self.soyad = soyad
        self.maas = maas
    
    def bilgileri_yazdir(self):
        print(f"İsim ve Soyisim: {self.ad} {self.soyad} Maaş: {self.maas}")
    
    def zam_yap(self):
        self.maas += self.maas * 0.10

class Yazilimci(Calisan):
    def zam_yap(self):
        self.maas += self.maas * 0.20
    
    def gorev_tanimi(self):
        print("Kodlama Yapar.")


class Muhasebeci(Calisan):
    def zam_yap(self):
        self.maas += self.maas * 0.15

    def gorev_tanimi(self):
        print("Para işlerine bakar.")

class Yonetici(Calisan):
    def zam_yap(self):
        self.maas += self.maas * 0.25

    def gorev_tanimi(self):
        print("Şirketi Yönetir.")


calisan = Calisan("Hüseyin", "Gülcan", 5000)
yazilimci = Yazilimci("Zahide", "Ozkaya", 3000)
muhasebeci = Muhasebeci("Beyza", "Kayhan", 7500)
yonetici = Yonetici("Buğrahan", "Duru", 10000)

calisan.bilgileri_yazdir()
yazilimci.bilgileri_yazdir()
muhasebeci.bilgileri_yazdir()
yonetici.bilgileri_yazdir()

yazilimci.gorev_tanimi()
muhasebeci.gorev_tanimi()
yonetici.gorev_tanimi()

calisan.zam_yap()
yazilimci.zam_yap()
muhasebeci.zam_yap()
yonetici.zam_yap()

calisan.bilgileri_yazdir()
yazilimci.bilgileri_yazdir()
muhasebeci.bilgileri_yazdir()
yonetici.bilgileri_yazdir()