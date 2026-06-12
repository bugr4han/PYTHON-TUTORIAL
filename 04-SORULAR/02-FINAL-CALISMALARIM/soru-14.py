# ------------------------------------------------------------
# SORU 14 - Flask Dinamik Sayfa ve URL Parametresi
# ------------------------------------------------------------
# Flask ile URL'den alinan bir parametreyi sayfada gosteren dinamik bir web
# uygulamasi yaziniz.
#
# Istenenler:
# - "/profil/<kullanici_adi>" seklinde bir route tanimlayiniz.
# - URL'den gelen kullanici adini HTML template icinde goruntuleyiniz.
# - Template icinde Jinja degisken kullanimi yer alsin.
# - Ana sayfadan ornek bir profil sayfasina link veriniz.
# - Uygulama debug modunda calistirilabilsin.

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def ana_sayfa():
    return '<a href="/profil/Ali">Ali profilini ac</a>'


@app.route("/profil/<kullanici_adi>")
def profil(kullanici_adi):
    return render_template("profil.html", kullanici=kullanici_adi)


if __name__ == "__main__":
    app.run(debug=True)
