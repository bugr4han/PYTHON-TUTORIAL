# ------------------------------------------------------------
# SORU 03 - Listede En Cok Tekrar Eden Sayiyi Bulma
# ------------------------------------------------------------
# Bir liste icindeki sayilar arasindan en fazla tekrar eden sayiyi ve bu sayinin
# kac kez tekrar ettigini bulan bir program yaziniz.
#
# Ornek liste:
# liste = [2, 2, 6, 6, 6, 6, 6, 5, 5, 5, 5]
#
# Beklenen cikti:
# En cok tekrar eden sayi: 6
# Tekrar sayisi: 5
#
# Istenenler:
# - Program herhangi bir sayi listesi ile calisabilsin.
# - En cok tekrar eden sayiyi bulunuz.
# - Bu sayinin tekrar adetini ekrana yazdiriniz.
# - Esitlik durumunda nasil bir sonuc uretilecegini kodunuzda belirgin hale
#   getiriniz.

liste = [2, 2, 6, 6, 6, 6, 6, 5, 5, 5, 5]

# 1. YOL: Sozluk kullanarak bulma
sozluk = {}

for i in range(len(liste)):
    sayi = liste[i]

    if sayi in sozluk:
        sozluk[sayi] += 1
    else:
        sozluk[sayi] = 1

en_cok_tekrar_eden = max(sozluk, key=sozluk.get)
tekrar_sayisi = sozluk[en_cok_tekrar_eden]
print("1. YOL")
print(f"En cok tekrar eden sayi: {en_cok_tekrar_eden}")
print(f"Tekrar sayisi: {tekrar_sayisi}")


# 2. YOL: count() kullanarak bulma
en_cok_tekrar_eden = max(liste, key=liste.count)
tekrar_sayisi = liste.count(en_cok_tekrar_eden)

print("\n2. YOL")
print(f"En cok tekrar eden sayi: {en_cok_tekrar_eden}")
print(f"Tekrar sayisi: {tekrar_sayisi}")