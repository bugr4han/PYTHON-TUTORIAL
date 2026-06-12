# 4. Kullanicidan ad, soyad ve dogum yili bilgilerini aliniz.
# Bu bilgilerle asagidaki gorevleri yapan bir program yaziniz:
# 1) Ad ve soyadi birlestirip tam isim olusturunuz.
# 2) Tam ismi tamamen buyuk harflerle ekrana yazdiriniz.
# 3) Tam ismin karakter sayisini bulunuz.
# 4) Dogum yilina gore kullanicinin yasini hesaplayiniz.
# 5) Sonucu f-string kullanarak duzenli bir cumle halinde yazdiriniz.

import datetime

isim = input("İsim Giriniz:")
soyisim = input("Soyisim Giriniz: ")
dogumTarihi = int(input("Dogum Tarihi Giriniz: "))

fullName = isim + " " + soyisim

print(fullName.upper())
print(len(isim+soyisim))

guncelYil = datetime.datetime.now().year

kullaniciYasi = guncelYil - dogumTarihi
print(f"Yaşı: {kullaniciYasi}")