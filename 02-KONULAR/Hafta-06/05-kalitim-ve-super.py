# ------------------------------------------------------------
# 5) KALITIM VE SUPER()
# ------------------------------------------------------------

print("Kalitim, bir sinifin baska bir sinifin ozellik ve davranislarini devralmasini saglar.\n")


class Kisi:
    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas

    def ozet(self):
        print(f"{self.ad} - {self.yas} yas")


class Musteri(Kisi):
    def __init__(self, ad, yas, musteri_no):
        super().__init__(ad, yas)
        self.musteri_no = musteri_no

    def ozet(self):
        super().ozet()
        print("Musteri no:", self.musteri_no)


class VipMusteri(Musteri):
    def __init__(self, ad, yas, musteri_no, puan):
        super().__init__(ad, yas, musteri_no)
        self.puan = puan

    def vip_selam(self):
        print(f"VIP hos geldiniz {self.ad}. Puaniniz: {self.puan}")


vip = VipMusteri("Zeynep", 30, "TR-0042", 9500)

print("Kalitim ornegi:")
vip.ozet()
vip.vip_selam()