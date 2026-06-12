# ------------------------------------------------------------
# 3) LAYOUT VE SECIM NESNELERI
# ------------------------------------------------------------
# Layout, pencere boyutu degistiginde nesnelerin duzenli yerlesmesini saglar.
# PDF'de QHBoxLayout, QVBoxLayout, setLayout(), addWidget(), addStretch() ve addLayout() anlatilir.

from PyQt5 import QtWidgets

uyg = QtWidgets.QApplication([])
pencere = QtWidgets.QWidget()
pencere.setWindowTitle("Layout ve Secimler")
etiket = QtWidgets.QLabel("Ornek")
buton = QtWidgets.QPushButton("Buton 1")
check = QtWidgets.QCheckBox("Konya")
# check.setText("Ankara")
radio1 = QtWidgets.QRadioButton("Evli")
# radio1.setText("IL")
radio2 = QtWidgets.QRadioButton("Bekar")
radio2.setText("Cinsiyet")

sayi = 0

def tikla():
    global sayi
    sayi = sayi + 1
    etiket.setText("Butona " + str(sayi) + " kez tiklandi")

    if check.isChecked():
        print("Konya secildi")

    if radio1.isChecked():
        print("Konya secildi")

buton.clicked.connect(tikla)

# PDF'deki sag alta yerlestirme ornegi:
yatay = QtWidgets.QHBoxLayout()
yatay.addStretch()
yatay.addWidget(buton)

dikey = QtWidgets.QVBoxLayout()
dikey.addWidget(etiket)
dikey.addWidget(check)
dikey.addWidget(radio1)
dikey.addWidget(radio2)
dikey.addStretch()
dikey.addLayout(yatay)

pencere.setLayout(dikey)
pencere.show()
uyg.exec_()