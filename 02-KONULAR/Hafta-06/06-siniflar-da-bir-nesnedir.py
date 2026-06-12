# ------------------------------------------------------------
# 6) SINIFLAR DA BIR NESNEDIR
# ------------------------------------------------------------

print("Python'da sadece veriler degil, siniflar da birer nesne gibi davranabilir.\n")


class BosKutu:
    pass


def kutu_uret():
    return BosKutu()


nesne = kutu_uret()

print("Donen degerin tipi:", type(nesne))
print("Olusturulan nesnenin sinifi:", nesne.__class__.__name__)

print("\nOzet:")
print("- Bir sinif, nesne olusturmak icin kullanilir.")
print("- Uretilen degerler de nesnedir.")
print("- Python'da siniflar da tasinabilir ve kullanilabilir yapilardir.")