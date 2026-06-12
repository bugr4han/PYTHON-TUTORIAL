class Kitap:
    def __init__(self, isim, yazar, tur):
        self.isim = isim
        self.yazar = yazar
        self.tur = tur

    def kitapEkle(kutuphane):
        isim = input("\nKitap adı: ")
        yazar = input("Yazar: ")
        tur = input("Tür (basılı / e): ")
        match tur:
            case "basılı":
                kitap = BasiliKitap(isim, yazar, int(input("Adet: ")))
            case "e":
                kitap = EKitap(isim, yazar, float(input("Boyut (MB): ")))
            case _:
                print("Geçersiz tür.")
                return

        kutuphane.append(kitap)
        print("\n--------------------------\nKitap başarıyla eklendi.\n--------------------------")

    def kitaplariListele(kutuphane):
        if not kutuphane:
            print("Kütüphanede henüz kitap yok.")
            return

        print("\n------------ Kitaplar ------------")
        for i, kitap in enumerate(kutuphane, 1):
            print(f"{i}.", end=" ")
            kitap.bilgileriGoster()

    def kitapSec(kutuphane):
        if not kutuphane:
            print("Kütüphane boş, önce kitap ekleyin.")
            return None

        Kitap.kitaplariListele(kutuphane)
        no = int(input("Kitap numarası: ")) - 1

        if 0 <= no < len(kutuphane):
            return kutuphane[no]

        print("Geçersiz numara!")
        return None
    
    def bilgileriGoster(self):
        print(f"{self.isim} - {self.yazar} ({self.tur})", end=" ")

class BasiliKitap(Kitap):
    def __init__(self, isim, yazar, adet):
        super().__init__(isim, yazar, "Basılı Kitap")
        self.adet = adet
        self.odunctakiAdet = 0

    def oduncAl(self):
        if self.adet > 0:
            self.adet -= 1
            self.odunctakiAdet += 1
            print(f'\n"{self.isim}" ödünç alındı. Kalan adet: {self.adet}')
        else:
            print(f'"{self.isim}" şu an mevcut değil.')

    def iadeEt(self):
        if self.odunctakiAdet > 0:
            self.adet += 1
            self.odunctakiAdet -= 1
            print(f'\n"{self.isim}" iade edildi. Güncel adet: {self.adet}')
        else:
            print(f'\n"{self.isim}" ödünçte değil, iade edilemez.')

    def bilgileriGoster(self):
        super().bilgileriGoster()
        print(f"(Adet: {self.adet} | Ödünçte: {self.odunctakiAdet})\n----------------------------------")

class EKitap(Kitap):
    def __init__(self, isim, yazar, boyut_mb):
        super().__init__(isim, yazar, "e-Kitap")
        self.boyut_mb = boyut_mb

    def bilgileriGoster(self):
        super().bilgileriGoster()
        print(f"(Boyut: {self.boyut_mb} MB)\n----------------------------------")

def main():
    menu = (
        "\n--------------------------"
        "\nKütüphanemize Hoşgeldiniz!"
        "\n--------------------------"
        "\n[1] - Kitap Ekle"
        "\n[2] - Kitapları Listele"
        "\n[3] - Kitap Ödünç Al"
        "\n[4] - Kitap İade Et"
        "\n[5] - Çıkış"
        "\n--------------------------"
        "\nSeçim: "
    )

    kutuphane = []
    
    while True:
        match input(menu):
            case "1":
                Kitap.kitapEkle(kutuphane)
            case "2":
                Kitap.kitaplariListele(kutuphane)
            case "3":
                kitap = Kitap.kitapSec(kutuphane)
                if isinstance(kitap, BasiliKitap):
                    kitap.oduncAl()
                elif kitap:
                    print("\nSadece basılı kitaplar ödünç alınabilir.")
            case "4":
                kitap = Kitap.kitapSec(kutuphane)
                if isinstance(kitap, BasiliKitap):
                    kitap.iadeEt()
                elif kitap:
                    print("\nSadece basılı kitaplar iade edilebilir.")
            case "5":
                break
            case _:
                print("Geçersiz seçim.")

main()