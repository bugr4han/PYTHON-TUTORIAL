# ============================================================
# STRING TEMELLERI
# ============================================================

print("String, metin tutmak icin kullanilir.\n")

tek_tirnak = 'Python'
cift_tirnak = "Programlama"
cok_satirli = """Bu metin
birden fazla
satira yayilabilir."""

print("tek_tirnak  ->", tek_tirnak)
print("cift_tirnak ->", cift_tirnak)
print("cok_satirli ->")
print(cok_satirli)

metin = "Merhaba Dunya"

print("\nKarakterlere erisim:")
print("Ilk karakter   ->", metin[0])
print("Ikinci karakter ->", metin[1])
print("Son karakter   ->", metin[-1])
print("Uzunluk        ->", len(metin))

print("\nDilimleme:")
print("metin[0:3]  ->", metin[0:3])  # x=0 (nereden başlasın), y=3 (nerede dursun), z=1 (kaçar kaçar gitsin)
print("metin[:7]   ->", metin[:7])   # x=0 (nereden başlasın), y=7 (nerede dursun), z=1 (kaçar kaçar gitsin)
print("metin[8:]   ->", metin[8:])   # x=8 (nereden başlasın), y=sonuna kadar (nerede dursun), z=1 (kaçar kaçar gitsin)
print("metin[::2]  ->", metin[::2])  # x=0 (nereden başlasın), y=sonuna kadar (nerede dursun), z=2 (kaçar kaçar gitsin)
print("metin[::-1] ->", metin[::-1]) # x=sondan başlasın, y=başa kadar dursun, z=-1 (geriye doğru kaçar kaçar gitsin)

print("\nString uzerinde dongu:")
for harf in "Python":
    print("-", harf)

# ============================================================
# STRING METOTLARI VE BIRLESTIRME
# ============================================================

metin = "  Python Programlama  "
print("Metin:", metin)
print("Metin:", repr(metin), "\n")  # Metni boşlukları da görünecek şekilde ekrana yazdırır
print("'Python' in metin ->", "Python" in metin)  # "Python" kelimesi metnin içinde var mı diye kontrol eder

print("\nEn cok kullanilan metotlar:")
print("strip()      ->", repr(metin.strip()))  # Baş ve sondaki boşlukları temizler
print("split()      ->", metin.strip().split())  # Metni listeye dönüştürür
print("replace()    ->", metin.replace("Programlama", "Dersi"))  # Metnin bir kısmını değiştirir
print("lower()      ->", metin.lower())  # Tüm harfleri küçük harfe çevirir
print("upper()      ->", metin.upper())  # Tüm harfleri büyük harfe çevirir
print("find('gram') ->", metin.find("gram"))  # Bulursa indeks, bulamazsa -1 döner
print("startswith('  Py') ->", metin.startswith("  Py"))  # Metin belirtilen ifade ile başlıyor mu
print("endswith('  ')     ->", metin.endswith("  "))  # Metin belirtilen ifade ile bitiyor mu
print("count('a')   ->", metin.count("a"))  # Belirtilen ifadenin kaç kez geçtiğini sayar

print("\nSik kullanilan diger metotlar:")
print("capitalize() ->", "python programlama".capitalize())  # İlk karakteri büyütür
print("title()      ->", "python programlama dili".title())  # Her kelimenin ilk harfini büyütür
print("format()     ->", "Merhaba {}, yasiniz {}".format("Ayse", 20))  # Degerleri sırayla yerleştirir
veriler = {"ad": "Mehmet", "yas": 25}
print("format_map() ->", "Ad: {ad}, Yas: {yas}".format_map(veriler))  # Sozluk ile formatlama yapar
print("join()       ->", " ".join(["Python", "ile", "ogreniyoruz"]))  # Listedeki metinleri araya boşluk koyarak birleştirir
print("index('thon') ->", metin.index("thon"))  # Bulursa indeks döner, bulamazsa hata verir
print("splitlines() ->", "ilk satir\nikinci satir".splitlines())  # Satır sonlarına göre böler
print("isalnum() ->", "Python123".isalnum())  # Harf ve rakam disinda karakter var mı kontrol eder
print("isalpha() ->", "Python".isalpha())  # Sadece harflerden mi oluşuyor kontrol eder
print("islower() ->", "python".islower())  # Tüm harfler küçük mü kontrol eder
print("isupper() ->", "PYTHON".isupper())  # Tüm harfler büyük mü kontrol eder
print("istitle() ->", "Python Programlama".istitle())  # Her kelime bas harfi buyuk mu kontrol eder

print("\nOrta duzeyde kullanilan metotlar:")
print("lstrip()     ->", repr(metin.lstrip()))  # Soldaki boşlukları temizler
print("rstrip()     ->", repr(metin.rstrip()))  # Sağdaki boşlukları temizler
print("partition(' ')  ->", "Python Programlama".partition(" "))  # İlk eşleşmeye göre 3 parçaya ayırır
print("rsplit('-', 1) ->", "2026-04-10".rsplit("-", 1))  # Sağdan başlayarak böler
print("rfind('a')   ->", metin.rfind("a"))  # Sağdan arama yapar, bulamazsa -1 döner
print("isdigit() ->", "123".isdigit())  # Sadece rakamlardan mı oluşuyor kontrol eder
print("isdecimal() ->", "123".isdecimal())  # Sadece ondalık rakamlardan mı oluşuyor kontrol eder
print("isnumeric() ->", "123".isnumeric())  # Sayisal karakterlerden mi oluşuyor kontrol eder
print("isspace() ->", "   \t".isspace())  # Sadece bosluk karakterlerinden mi oluşuyor kontrol eder
print("isidentifier() ->", "degisken_1".isidentifier())  # Python degisken ismi olabilir mi kontrol eder

print("\nDaha az kullanilan ama faydali metotlar:")
print("casefold()   ->", "PyThOn".casefold())  # Daha güçlü küçük harfe çevirme yapar
print("swapcase()   ->", "PyThOn".swapcase())  # Buyuk harfleri kucuk, kucuk harfleri buyuk yapar
print("center(25, '-') ->", "Python".center(25, "-"))  # Metni ortalar
print("ljust(15, '.')  ->", "Python".ljust(15, "."))  # Metni sola yaslar
print("rjust(15, '.')  ->", "Python".rjust(15, "."))  # Metni saga yaslar
print("zfill(8)        ->", "42".zfill(8))  # Basa sifir ekleyerek sabit uzunluk oluşturur
print("expandtabs(4)   ->", "ad\tsoyad\tsehir".expandtabs(4))  # Tab bosluklarini genisletir
print("rindex('a')  ->", metin.rindex("a"))  # Sağdan arama yapar, bulamazsa hata verir
print("rpartition(' ') ->", "Python Programlama Dili".rpartition(" "))  # Son eşleşmeye göre 3 parçaya ayırır
print("isprintable() ->", "Merhaba123".isprintable())  # Yazdirilabilir karakterlerden mi oluşuyor kontrol eder

print("\nCeviri ve donusum islemleri:")
ceviri_tablosu = str.maketrans({"a": "@", "e": "3", "i": "1"})
print("maketrans() ve translate() ->", "adem ile python".translate(ceviri_tablosu))  # Karakterleri tabloya göre dönüştürür
print("encode()     ->", "Python".encode("utf-8"))  # String veriyi byte tipine çevirir

print("\nBirlestirme:")  # Birleştirme başlığını yazdırır
ad = "Ada"  # ad değişkenine "Ada" değerini atar
soyad = "Lovelace"  # soyad değişkenine "Lovelace" değerini atar
print("+' ile  ->", ad + " " + soyad)  # + operatörü ile iki metni birleştirir
