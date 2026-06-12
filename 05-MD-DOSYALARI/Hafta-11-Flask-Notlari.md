# Hafta 11 - Flask Notlari

Bu hafta Python ile basit web uygulamalari gelistirmek icin Flask temelleri anlatilir: route, template, dinamik URL, GET/POST ve form islemleri.

## 1. Flask Temel Uygulama

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def anasayfa():
    return "Ana Sayfaya Hosgeldiniz"

if __name__ == "__main__":
    app.run(debug=True)
```

```text
Flask(__name__) = uygulama nesnesi olusturur
@app.route("/") = URL adresi tanimlar
return          = tarayiciya cevap gonderir
app.run()       = yerel sunucuyu baslatir
debug=True      = gelistirme modunu acar
```

## 2. Birden Fazla Route

```python
@app.route("/")
def anasayfa():
    return "Ana sayfa"

@app.route("/ders")
def ders():
    return "Flask Dersi"
```

Her route farkli URL adresine cevap verir.

## 3. Template Kullanimi

HTML dosyalari `templates` klasoru icinde tutulur.

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def anasayfa():
    konu = "Python Flask"
    bilgi = {"ders": "Python", "konu": "Flask"}
    return render_template("anasayfa.html", konu=konu, bilgi=bilgi)
```

HTML icinde gelen veriler:

```html
<h1>{{ konu }}</h1>
<p>{{ bilgi.ders }}</p>
```

## 4. Dinamik URL

URL icinden deger alma:

```python
@app.route("/kullanici/<isim>")
def kullanici(isim):
    return f"Merhaba {isim}"
```

Sayi alma:

```python
@app.route("/topla/<int:sayi1>/<int:sayi2>")
def topla(sayi1, sayi2):
    return f"Toplam: {sayi1 + sayi2}"
```

Ornek:

```text
/kullanici/Ali     -> isim = "Ali"
/topla/10/20       -> sayi1 = 10, sayi2 = 20
```

## 5. GET ve POST

GET, sayfayi acmak icin kullanilir. POST, formdan veri gondermek icin kullanilir.

```python
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "GET":
        return render_template("form.html")

    if request.method == "POST":
        kullanici = request.form.get("kullanici")
        sifre = request.form.get("sifre")
        return f"Kullanici: {kullanici}, Sifre: {sifre}"
```

HTML tarafinda `name` degeri Python tarafindaki `request.form.get()` ile ayni olmalidir.

```html
<input name="kullanici">
<input name="sifre">
```

## 6. Form Mantigi

```text
1. Kullanici /form adresini acar.
2. Flask GET istegi alir ve form.html sayfasini gosterir.
3. Kullanici formu doldurup gonderir.
4. Flask POST istegi alir.
5. request.form.get() ile bilgiler okunur.
```

## Kisa Ozet

```text
Flask(__name__)          = uygulama olusturur
@app.route("/")          = URL tanimlar
return                   = cevap gonderir
app.run(debug=True)      = sunucuyu baslatir
render_template()        = HTML sayfasi dondurur
templates/               = HTML klasoru
{{ degisken }}           = HTML icinde veri yazdirir
<isim>                   = dinamik URL metni
<int:sayi>               = dinamik URL sayisi
methods=["GET", "POST"]  = route istek turleri
request.method           = GET mi POST mu?
request.form.get("ad")   = form verisini alir
```

