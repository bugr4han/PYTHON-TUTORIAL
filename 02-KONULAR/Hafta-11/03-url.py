# ------------------------------------------------------------
# 3) DINAMIK URL
# ------------------------------------------------------------
# Dinamik URL, adresin icinden veri almak demektir.
# Ornek: /kullanici/Ali adresinde "Ali" bilgisi fonksiyona gelir.
#
# Derste temel olarak sunlar anlatildi:
# - URL icinden metin alma
# - URL icinden sayi alma
# - Alinan bilgiyi sayfada gosterme

from flask import Flask

app = Flask(__name__)


@app.route("/")
def anasayfa():
    return "Dinamik URL ornekleri"


# Ornek: http://127.0.0.1:5000/kullanici/Ali
@app.route("/kullanici/<isim>")
def kullanici(isim):
    return f"Merhaba {isim}"


# Ornek: http://127.0.0.1:5000/topla/10/20
@app.route("/topla/<int:sayi1>/<int:sayi2>")
def topla(sayi1, sayi2):
    return f"Toplam: {sayi1 + sayi2}"

@app.route("/tekrarla/<isim>/<int:sayac>")
def islem(isim, sayac):
    text = ""
    for i in range(sayac):
        text += str(i+1) + ". " + isim + "<br>"

    return f"<h1>{text}</h1>"

if __name__ == "__main__":
    app.run(debug=True)