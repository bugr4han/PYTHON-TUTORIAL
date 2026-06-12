# ------------------------------------------------------------
# 2) PYQT WIDGETLARI
# ------------------------------------------------------------
# Widget, pencere icinde gorulen her bir arayuz parcasidir.

from PyQt5 import QtGui, QtWidgets

uyg = QtWidgets.QApplication([])
pencere = QtWidgets.QWidget()
pencere.setWindowTitle("Temel Widgetlar")
pencere.setGeometry(100, 200, 500, 320)

# QLabel: Yazi veya resim gostermek icin kullanilir.
etiket = QtWidgets.QLabel(pencere)

# Kendi PNG resmimizi gostermek istersek:
# 1) PNG dosyasi Python dosyasi ile ayni klasorde olursa sadece adini yazariz.
# 2) Farkli klasordeyse klasor yolunu da yazariz: "resimler/logo.png"
# 3) setPixmap(), resmi QLabel icinde gosterir.
png_resim = QtGui.QPixmap("resim.png")
png_resim = png_resim.scaled(120, 80)
etiket.setPixmap(png_resim)
etiket.setGeometry(30, 40, 130, 90)

# QLineEdit: Tek satirlik bilgi giris alani olusturur.
giris = QtWidgets.QLineEdit(pencere)
giris.setText("Adiniz")
giris.move(300, 100)
giris.setEchoMode(QtWidgets.QLineEdit.Password)
a = giris.text()

# QPushButton: Tiklanabilir buton olusturur.
buton = QtWidgets.QPushButton(pencere)
buton.setText("Buton 1")
buton.move(100, 25)

# QTextEdit: Cok satirli metin giris alani olusturur.
metin = QtWidgets.QTextEdit(pencere)
metin.setText("Adres")
metin.move(100, 10)
metin.setGeometry(50, 50, 300, 250)
b = metin.toPlainText()
# metin.clear()  # TextEdit icindeki yaziyi temizler.


def tikla():
    print("Butona tiklandi")
    etiket.setToolTip(giris.text())
    print("QLineEdit icindeki metin:", a)
    print("QTextEdit icindeki metin:", b)

buton.clicked.connect(tikla)
pencere.show()
uyg.exec_()