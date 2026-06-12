# ------------------------------------------------------------
# 2) TEMPLATE VE VERI GONDERME
# ------------------------------------------------------------
# Template, ayri HTML dosyasi demektir.
# Flask HTML dosyalarini templates klasoru icinde arar.
#
# Derste temel olarak sunlar anlatildi:
# - render_template() ile HTML sayfasi acma
# - Python'dan HTML'e veri gonderme
# - HTML icinde {{ ... }} ile gelen veriyi yazdirma
#
# Bu dosya templates/anasayfa.html dosyasini kullanir.

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def anasayfa():
    konu = "Python Flask"
    bilgi = {"ders": "Python", "konu": "Flask"}
    return render_template("anasayfa.html", konu=konu, bilgi=bilgi)


if __name__ == "__main__":
    app.run(debug=True)