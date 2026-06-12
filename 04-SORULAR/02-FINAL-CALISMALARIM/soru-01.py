# ------------------------------------------------------------
# SORU 01 - Flask GET ve POST Kullanimi
# ------------------------------------------------------------
# Flask ile calisan basit bir kullanici giris uygulamasi yaziniz.
#
# Istenenler:
# - Formda kullanici adi, sifre ve yas alanlari bulunsun.
# - Sayfa ilk acildiginda GET istegi ile form goruntulensin.
# - Form gonderildiginde POST istegi ile gelen bilgiler okunsun.
# - Bos alan varsa veya kullanici 18 yasindan kucukse uygun mesaj verilsin.
# - Kullanici adi "admin" ve sifre "123456" ise yonetici mesaji verilsin.
# - Diger durumlarda girisin basarili oldugu yazdirilsin.
# - Kosullar if, elif ve else kullanilarak kontrol edilsin.


from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def anasayfa():
    return '<a href="/form">Giris formunu ac</a>'


@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "GET":
        return render_template("form.html")

    if request.method == "POST":
        kullanici = request.form.get("kullanici")
        sifre = request.form.get("sifre")
        yas = request.form.get("yas")

        if not kullanici or not sifre or not yas or int(yas) < 18:
            mesaj = "Bilgileri eksiksiz giriniz ve yasiniz 18 veya uzeri olsun."
        elif kullanici == "admin" and sifre == "123456":
            mesaj = "Yonetici girisi basarili."
        else:
            mesaj = f"Merhaba {kullanici}, giris basarili."

        return render_template("sonuc.html", mesaj=mesaj)


if __name__ == "__main__":
    app.run(debug=True)
