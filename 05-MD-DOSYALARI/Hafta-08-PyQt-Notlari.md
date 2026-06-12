# Hafta 08 - PyQt Notlari

Bu hafta Python ile grafiksel arayuz gelistirmek icin PyQt temelleri anlatilir: pencere olusturma, widgetlar, layout, sinifli pencere ve menu.

## 1. Temel PyQt Uygulamasi

PyQt arayuzunun temel adimlari:

```text
1. QApplication olusturulur.
2. QWidget veya QMainWindow ile pencere hazirlanir.
3. show() ile pencere gosterilir.
4. exec_() ile uygulama dongusu baslatilir.
```

```python
from PyQt5 import QtWidgets

app = QtWidgets.QApplication([])
pencere = QtWidgets.QWidget()
pencere.setWindowTitle("Python")
pencere.setGeometry(100, 200, 400, 200)
pencere.show()
app.exec_()
```

## 2. Temel Widgetlar

Widget, pencere icindeki arayuz parcasidir.

```python
etiket = QtWidgets.QLabel(pencere)
giris = QtWidgets.QLineEdit(pencere)
buton = QtWidgets.QPushButton(pencere)
metin = QtWidgets.QTextEdit(pencere)
```

Sik kullanilanlar:

```text
QLabel      = yazi veya resim gosterir
QLineEdit   = tek satirlik giris alani
QPushButton = buton
QTextEdit   = cok satirli metin alani
QPixmap     = resim yuklemek icin kullanilir
```

## 3. Sinyal ve Slot Mantigi

Butona tiklaninca fonksiyon calistirmak:

```python
def tikla():
    print("Butona tiklandi")

buton.clicked.connect(tikla)
```

Bu yapiya genel olarak sinyal-slot mantigi denir.

## 4. Layout

Layout, pencere boyutu degisince widgetlarin duzenli yerlesmesini saglar.

```python
yatay = QtWidgets.QHBoxLayout()
dikey = QtWidgets.QVBoxLayout()

dikey.addWidget(etiket)
dikey.addWidget(buton)
pencere.setLayout(dikey)
```

```text
QHBoxLayout = yatay yerlesim
QVBoxLayout = dikey yerlesim
addWidget() = widget ekler
addStretch()= bosluk ekler
addLayout() = layout icine layout ekler
```

## 5. Secim Widgetlari

```python
check = QtWidgets.QCheckBox("Konya")
radio1 = QtWidgets.QRadioButton("Evli")
radio2 = QtWidgets.QRadioButton("Bekar")
```

Secili mi kontrolu:

```python
if check.isChecked():
    print("Secildi")
```

## 6. Sinif Kullanarak Pencere

Arayuz buyudukce pencereyi sinif icinde toplamak daha okunur olur.

```python
class Pencere(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 200, 400, 450)
        self.arayuz()

    def arayuz(self):
        self.etiket = QtWidgets.QLabel("Ornek", self)
        self.buton = QtWidgets.QPushButton("Buton", self)
        self.buton.clicked.connect(self.tikla)
        self.show()

    def tikla(self):
        self.etiket.setText("Tiklandi")
```

## 7. Menu Olusturma

Menu icin `QMainWindow` kullanilir.

```python
menu = QtWidgets.QMainWindow()
menubar = menu.menuBar()

yeni = menubar.addMenu("Yeni")
cikis = QtWidgets.QAction("Cikis", menu)
yeni.addAction(cikis)
```

Alt menu:

```python
duzen = menubar.addMenu("Duzen")
islemler = duzen.addMenu("Islemler")
islemler.addAction(QtWidgets.QAction("Kopyala", menu))
```

Kisayol ve tiklama:

```python
cikis.setShortcut("Ctrl+Q")
cikis.triggered.connect(lambda: print("Cikis"))
```

## Kisa Ozet

```text
QApplication       = uygulama nesnesi
QWidget            = temel pencere
QMainWindow        = menu destekli ana pencere
setWindowTitle()   = pencere basligi
setGeometry()      = konum ve boyut
show()             = pencereyi gosterir
exec_()            = uygulama dongusu
QLabel             = yazi/resim
QLineEdit          = tek satir giris
QTextEdit          = cok satir metin
QPushButton        = buton
clicked.connect()  = tiklama olayina fonksiyon baglar
QHBoxLayout        = yatay layout
QVBoxLayout        = dikey layout
QCheckBox          = coklu secim
QRadioButton       = tekli secim
menuBar()          = menu cubugu
addMenu()          = menu ekler
addAction()        = menu elemani ekler
```
