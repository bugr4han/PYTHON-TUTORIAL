# 20. Fonksiyonlar konusuna uygun bir kutuphane takip sistemi tasarlayiniz.
# 1) kitap_ekle(ad, yazar, sayfa_sayisi) adinda bir fonksiyon yaziniz.
# 2) Bu fonksiyon eklenen kitabi bir sozluk olarak dondursun.
# 3) Birden fazla kitabi bir listede saklayiniz.
# 4) sayfa_sayisi 300'den buyuk olan kitaplari ayri bir listede toplayan ikinci bir fonksiyon yaziniz.
# 5) Tum kitaplari gezen ve ekrana duzenli bicimde yazdiran baska bir fonksiyon daha yaziniz.
# 6) En az 4 farkli kitap ile programinizi test ediniz.

def kitap_ekle(ad, yazar, sayfa_sayisi):
    myDict = {
        "ad": ad,
        "yazar": yazar,
        "sayfa": sayfa_sayisi
    }

    return myDict

def sayfa_kontrol(kitaplar):
    uzunKitaplar = []
    for kitap in kitaplar:
        if kitap["sayfa"] >= 300:
                uzunKitaplar.append(kitap)
            
    return uzunKitaplar
 
def kitap_listele(kitapListesi):
    for kitap in kitapListesi:
        for x,y in kitap.items():
            print(f"{x}:{y}")
        print("---------------------")

kitap1 = kitap_ekle("Kitap1", "Yazar1", 200)
kitap2 = kitap_ekle("Kitap2", "Yazar2", 250)
kitap3 = kitap_ekle("Kitap3", "Yazar3", 300)
kitap4 = kitap_ekle("Kitap4", "Yazar4", 350)
kitapListem = [kitap1, kitap2, kitap3, kitap4]


kitap_listele(kitapListem)
print(sayfa_kontrol(kitapListem))