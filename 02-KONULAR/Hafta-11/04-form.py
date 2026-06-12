# ------------------------------------------------------------
# 4) GET, POST VE FORM
# ------------------------------------------------------------
# GET:
# - Sayfayi tarayicida acarken kullanilir.
# - Form sayfasi ilk acildiginda genelde GET istegi gelir.
# - Bu ornekte GET gelirse templates/form.html dosyasi gosterilir.
#
# POST:
# - Formdaki bilgileri Flask tarafina gondermek icin kullanilir.
# - Kullanici formu doldurup Gonder butonuna basinca POST istegi gelir.
# - request.form.get("alan_adi") ile input'lardan gelen bilgi okunur.
#
# HTML tarafinda input name degeri ile Python tarafindaki get() ayni olmalidir.
# Ornek:
# <input name="kullanici">
# request.form.get("kullanici")
#
# Bu dosya sadece templates/form.html dosyasini kullanir.

from flask import *

app = Flask(__name__)

# /form adresi hem GET hem POST kabul eder.
# methods yazilmazsa Flask varsayilan olarak sadece GET kabul eder.
@app.route("/form", methods=["GET", "POST"])
def form():
    # Once GET kontrol edilir.
    # GET istegi geldiyse form sayfasi acilir.
    if request.method == "GET":
        return render_template("form.html")

    # POST istegi geldiyse form gonderilmis demektir.
    if request.method == "POST":
        kullanici = request.form.get("kullanici")
        sifre = request.form.get("sifre")

        return f"<h1>Kullanici adi: {kullanici}</h1><h2>Sifre: {sifre}</h2>"

if __name__ == "__main__":
    app.run(debug=True)