# ------------------------------------------------------------
# SORU 04 - Dosyaya Yazma ve Dosyadan Okuma
# ------------------------------------------------------------
# Kullanicidan alinan ogrenci bilgilerini bir metin dosyasina kaydeden ve daha
# sonra dosyadaki tum kayitlari ekrana yazdiran bir program yaziniz.
#
# Istenenler:
# - Kullanici ad, soyad ve not bilgisi girsin.
# - Bilgiler "ogrenciler.txt" dosyasina eklensin.
# - Dosya kapatildiktan sonra tekrar acilsin ve icindeki kayitlar okunsun.
# - open(), write(), read() veya readlines() fonksiyonlari kullanilsin.
# - Dosya islemlerinde with open(...) yapisi tercih edilsin.

ad = input("Ad: ")
soyad = input("Soyad: ")
notu = input("Not: ")

with open("ogrenciler.txt", "a") as dosya:
    dosya.write(f"{ad} {soyad} - {notu}\n")

with open("ogrenciler.txt", "r") as dosya:
    print(dosya.read())
