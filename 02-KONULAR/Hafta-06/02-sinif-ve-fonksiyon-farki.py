# ------------------------------------------------------------
# 2) SINIF VE FONKSIYON FARKI
# ------------------------------------------------------------

print("Fonksiyonlar ve siniflar farkli sekilde calisir.\n")


def ornek_fonksiyon():
    print("Fonksiyon ancak cagrildiginda calisir.")


class OrnekSinif:
    print("Sinif govdesi, sinif tanimlandigi anda bir kez calisir.")

    def mesaj_ver(self):
        print("Bu metot, nesne olusturulup cagrilmadan calismaz.")


print("\nSimdi fonksiyonu cagiriyoruz:")
ornek_fonksiyon()

print("\nHenuz OrnekSinif.mesaj_ver() calismadi.")
print("Cunku siniftan nesne olusturup metodu cagirmadik.")

# Nesne olusturup metodu cagirinca calisir
nesne = OrnekSinif()
nesne.mesaj_ver()