# ------------------------------------------------------------
# 5) PYQT ILE MENU OLUSTURMA
# ------------------------------------------------------------
# Menu kullanmak icin QMainWindow gerekir.
# menuBar() ust menu barini, addMenu() menu basliklarini, addAction() alt menuleri olusturur.

from PyQt5 import QtWidgets

uyg = QtWidgets.QApplication([])
menu = QtWidgets.QMainWindow()
menu.setWindowTitle("Menu Ornegi")

menubar = menu.menuBar()
yeni = menubar.addMenu("Yeni")
duzen = menubar.addMenu("Duzen")

dosyaac = QtWidgets.QAction("Dosya Ac", menu)
cikis = QtWidgets.QAction("Cikis", menu)
yeni.addAction(dosyaac)
yeni.addAction(cikis)

kes = QtWidgets.QAction("Kes", menu)
kopyala = QtWidgets.QAction("Kopyala", menu)
yapistir = QtWidgets.QAction("Yapistir", menu)

duzen.addAction(kes)
islemler = duzen.addMenu("Islemler")
islemler.addAction(kopyala)
islemler.addAction(yapistir)

cikis.setShortcut("Ctrl+Q")

# PDF'deki tek fonksiyonlu ilk ornek:
def sonuc_basit():
    print("Cikis yapildi")

# PDF'deki birden fazla menu icin tek fonksiyon ornegi:
def sonuc(x):
    if x == "cikis":
        print("Cikis yapildi")
    if x == "kes":
        print("Kes yapildi")

cikis.triggered.connect(sonuc_basit)
cikis.triggered.connect(lambda: sonuc("cikis"))
kes.triggered.connect(lambda: sonuc("kes"))

# Ana pencerenin ortasina ayrica bir tasarim yerlestirilebilir.
pencere = QtWidgets.QWidget()
menu.setCentralWidget(pencere)
menu.show()
uyg.exec_()