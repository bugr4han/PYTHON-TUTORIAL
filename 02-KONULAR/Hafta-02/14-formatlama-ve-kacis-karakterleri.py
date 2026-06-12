# ============================================================
# PRINT, FORMATLAMA, KACIS KARAKTERLERI VE INPUT
# ============================================================
isim = "Ahmet"
puan = 93.456
sehir = "Konya"
plaka = 42
# ============================================================
# Formatlama, değişkenleri yazının içine düzenli bir şekilde yerleştirmek için kullanılır.
# Bu sayede ekrana daha okunaklı ve daha güzel çıktılar verebiliriz.

format_ile_metin = "Merhaba {}, puanın {:.1f}".format(isim, puan)
f_string_ile_metin = f"Merhaba {isim}, puanın {puan:.1f}"
sehir_bilgisi = f"{sehir} şehrinin plaka kodu {plaka}"
islem_sonucu = "{} + {} = {}".format(3, 5, 3 + 5)

print("format() örneği ->", format_ile_metin)
print("f-string örneği ->", f_string_ile_metin)
print("Şehir bilgisi ->", sehir_bilgisi)
print("İşlem örneği ->", islem_sonucu)

# Açıklama:
# format() yöntemi, değerleri sonradan yazının içine yerleştirir.
# f-string yöntemi ise daha kısa, daha modern ve daha okunaklı bir kullanım sunar.
# {:.1f} ifadesi, ondalıklı sayıyı virgülden sonra 1 basamak göstermek için kullanılır.
# ============================================================
# Kaçış karakterleri, metin içinde özel işlemler yapmak için kullanılır.
# Örneğin yeni satıra geçmek, tab boşluğu bırakmak veya tırnak işareti yazdırmak için işe yarar.

# \n ifadesi yeni satıra geçirir.
# \t ifadesi tab boşluğu bırakır.
# \" ifadesi çift tırnak yazdırır.
# \\ ifadesi ters slash karakterini yazdırır.
# raw string kullanılırsa kaçış karakterleri özel anlam taşımaz.

satir_atlama_ornegi = "Merhaba\nDünya"
tab_boslugu_ornegi = "Python\tDers"
tirnak_ornegi = "\"Python\""
dosya_yolu = "C:\\Users\\jarvis\\Desktop"
raw_yol = r"C:\Users\jarvis\Desktop"

print("Satır atlama örneği:")
print(satir_atlama_ornegi)
print("\nTab boşluğu örneği:")
print(tab_boslugu_ornegi)
print("\nTırnak yazdırma örneği:")
print(tirnak_ornegi)
print("\nDosya yolu örneği:")
print(dosya_yolu)
print("\nRaw string örneği:")
print(raw_yol)