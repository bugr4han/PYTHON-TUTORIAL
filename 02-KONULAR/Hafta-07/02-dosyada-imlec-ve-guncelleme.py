# ------------------------------------------------------------
# 2) DOSYADA IMLEC VE GUNCELLEME
# ------------------------------------------------------------
# Dosya okurken veya yazarken Python'un dosya icinde bir imleci vardir.
# Bu imlec, bir sonraki okuma/yazma isleminin nereden baslayacagini belirler.
# tell(), imlecin dosyadaki mevcut konumunu verir.
# seek(konum), imleci istenen konuma tasir.
# r+ kipi, dosyada hem okuma hem yazma yapar.

dosya_adi = "telefon.txt"

dosya = open(dosya_adi, "w", encoding="utf-8")
dosya.writelines(["Ali\n", "Ayse\n", "Zeynep\n"])
# writelines(), string listesini dosyaya yazar.
# Her satirin alt satira gecmesi icin \n kullanilir.
dosya.close()

dosya = open(dosya_adi, "r+", encoding="utf-8")

print("Dosya ilk acildiginda imlec konumu:", dosya.tell())
# Dosya ilk acildiginda imlec genelde 0. konumdadir.
# 0. konum dosyanin basidir.

ilk_bes_karakter = dosya.read(5)
# read(5), imlecin bulundugu yerden itibaren 5 karakter okur.
print("Okunan ilk 5 karakter:", ilk_bes_karakter)
print("5 karakter okuduktan sonra imlec konumu:", dosya.tell())
# Okuma yapildikca imlec ileri gider.

dosya.seek(0)
# seek(0), imleci tekrar dosyanin basina getirir.
print("seek(0) sonrasi imlec konumu:", dosya.tell())

icerik = dosya.read()
# read(), imlecin oldugu yerden dosyanin sonuna kadar okur.
print("Tum icerik okunduktan sonra imlec konumu:", dosya.tell())

dosya.seek(0)
# Basa yazmak icin imleci tekrar 0. konuma aldik.
dosya.write("Konya\n" + icerik)
# r+ kipinde yazma islemi imlecin bulundugu yerden baslar.
# Burada dosyanin basina "Konya" satirini ekliyoruz.
dosya.close()