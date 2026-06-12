# ------------------------------------------------------------
# 1) __name__ VE MODULER YAPI
# ------------------------------------------------------------

print("Python'da bir dosya dogrudan calistirilabilir ya da baska bir dosyada modul olarak kullanilabilir.\n")

SESLI_HARFLER = "aeiioouuAEIİOÖUÜaeıioöuü"


def sesli_harf_say(kelime):
    sayac = 0
    for harf in kelime:
        if harf in SESLI_HARFLER:
            sayac += 1
    return sayac


def raporla(kelime):
    print(f"{kelime!r} icinde {sesli_harf_say(kelime)} sesli harf var.")


print("__name__ degeri:", __name__)

if __name__ == "__main__":
    print("Bu dosya dogrudan calistirildigi icin alttaki kod blogu calisti:")
    raporla("Yapay Zeka")

print("\nOzet:")
print("- __name__, dosyanin nasil calistirildigini gosterir.")
print("- __name__ == '__main__' ise dosya dogrudan acilmistir.")
print("- Bu yapi, modul yazarken cok kullanilir.")
