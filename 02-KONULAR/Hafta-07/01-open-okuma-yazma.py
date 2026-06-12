# ------------------------------------------------------------
# 1) open() ILE DOSYA OKUMA VE YAZMA
# ------------------------------------------------------------
# open(), dosya acmak icin kullanilir.
# w kipi: Dosyaya yazar; dosya varsa eski icerigi siler.
# a kipi: Dosyanin sonuna ekleme yapar.
# r kipi: Dosyayi okur; dosya yoksa hata verir.
# close(), with kullanilmadiginda dosyayi kapatmak icin zorunludur.

dosya_adi = "telefon.txt"

dosya = open(dosya_adi, "w", encoding="utf-8")
dosya.write("Ali\n")
dosya.write("Ayse\n")
dosya.close()

dosya = open(dosya_adi, "a", encoding="utf-8")
dosya.write("Mehmet\n")
dosya.close()

dosya = open(dosya_adi, "w", encoding="utf-8")
dosya.writelines(["Ali\n", "Ayse\n", "Zeynep\n"])
# writelines(), stringlerden olusan listeyi dosyaya sirayla yazar.
# Otomatik satir atlamaz; bu yuzden satir sonlarina \n eklenir.
dosya.close()

dosya = open(dosya_adi, "r", encoding="utf-8")
icerik = dosya.read()
# read(), dosyanin tum icerigini tek string olarak dondurur.
print("With kullanmadan okunan icerik:")
print(icerik)
dosya.close()

dosya = open(dosya_adi, "r", encoding="utf-8")
ilk_satir = dosya.readline()
# readline(), dosyadan tek satir okur ve string olarak dondurur.
print("readline() ile okunan ilk satir:")
print(ilk_satir)
dosya.close()

dosya = open(dosya_adi, "r", encoding="utf-8")
satirlar = dosya.readlines()
# readlines(), dosyadaki tum satirlari liste olarak dondurur.
print("readlines() ile okunan satirlar:")
print(satirlar)
dosya.close()
