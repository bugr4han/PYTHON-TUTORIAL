# ------------------------------------------------------------
# SORU 15 - Flask Jinja Kosul ve Dongu Kullanimi
# ------------------------------------------------------------
# Flask ve Jinja template yapisini kullanarak ogrenci notlarini listeleyen bir
# web sayfasi hazirlayiniz.
#
# Istenenler:
# - Flask tarafinda ogrenci adlari ve notlarini iceren bir liste olusturunuz.
# - Listeyi render_template ile HTML sayfasina gonderiniz.
# - Template icinde for dongusu ile ogrencileri listeleyiniz.
# - Notu 50 ve uzeri olanlar icin "Gecti", digerleri icin "Kaldi" yazdiriniz.
# - Jinja kosul yapisi ve dongu yapisi birlikte kullanilsin.

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def ana_sayfa():
    ogrenciler = [("Ali", 70), ("Ayse", 45), ("Can", 80)]
    return render_template("ogrenciler.html", ogrenciler=ogrenciler)


if __name__ == "__main__":
    app.run(debug=True)
