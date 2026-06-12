# ------------------------------------------------------------
# 2) PARAMETRELER VE ARGUMANLAR
# ------------------------------------------------------------

print("Fonksiyonlara bilgi gondermek icin parametre ve arguman kullanilir.\n")


def profil_olustur(ad, soyad="Bilinmiyor", *etiketler, sehir=None, **ek_bilgiler):
    print(f"Ad       : {ad}")
    print(f"Soyad    : {soyad}")
    print(f"Sehir    : {sehir}")
    print(f"Etiketler: {etiketler}")
    print(f"Ek bilgi : {ek_bilgiler}")


profil_olustur(
    "Ali",
    "Yilmaz",
    "ogrenci",
    "python",
    sehir="Konya",
    yas=20,
    bolum="Yazilim",
)

print("\nOzet:")
print("- Normal parametreler dogrudan sirayla deger alir.")
print("- Varsayilan parametreler deger verilmezse otomatik kullanilir.")
print("- *args, fazladan konumsal degerleri toplar.")
print("- **kwargs, fazladan anahtar-deger bilgilerini toplar.")
