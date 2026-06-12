# ------------------------------------------------------------
# 1) FLASK TEMEL
# ------------------------------------------------------------
# Flask, Python ile basit web sayfalari hazirlamak icin kullanilir.
# Derste temel olarak sunlar anlatildi:
# - Flask uygulamasi olusturma
# - URL adresi tanimlama
# - Tarayiciya metin gonderme
#
# Temel mantik:
# - Flask(__name__) uygulamayi olusturur.
# - @app.route("/") hangi adreste hangi fonksiyonun calisacagini soyler.
# - return, tarayiciya gidecek cevaptir.
# - app.run(), yerel sunucuyu baslatir.

from flask import Flask

app = Flask(__name__)


# Ana sayfa: http://127.0.0.1:5000/
@app.route("/")
def anasayfa():
    return "Ana Sayfaya Hosgeldiniz"


# Ikinci sayfa: http://127.0.0.1:5000/ders
@app.route("/ders")
def ders():
    return "Flask Dersi"

if __name__ == "__main__":
    app.run(debug=True)
