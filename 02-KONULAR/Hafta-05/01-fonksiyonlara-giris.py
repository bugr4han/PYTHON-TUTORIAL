# ------------------------------------------------------------
# 1) FONKSIYONLARA GIRIS
# ------------------------------------------------------------

print("Fonksiyonlar, tekrar eden kodlari tek bir yerde toplamak icin kullanilir.\n")


def merhaba_de():
    print("Merhaba, Python dunyasina hos geldin!")


def kisi_tanit(ad, yas):
    print(f"{ad} {yas} yasindadir.")


def sehirleri_yazdir(sehirler):
    print("Sehirler:")
    for sehir in sehirler:
        print("-", sehir)


merhaba_de()
kisi_tanit("Zeynep", 22)
sehirleri_yazdir(["Konya", "Ankara", "Izmir"])