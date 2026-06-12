# ------------------------------------------------------------
# SORU 08 - PyQt Layout ve Secim Elemanlari
# ------------------------------------------------------------
# PyQt ile kullanicidan ders secimi alan bir pencere uygulamasi yaziniz.
#
# Istenenler:
# - Pencerede en az 3 ders secenegi bulunsun.
# - Secenekler QRadioButton veya QCheckBox ile hazirlansin.
# - Bir butona basildiginda secilen ders veya dersler QLabel uzerinde
#   goruntulensin.
# - Arayuzde QVBoxLayout veya QHBoxLayout kullanilsin.
# - Secim yapilmamissa kullaniciya uygun bir mesaj verilsin.

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QCheckBox
from PyQt5.QtWidgets import QPushButton, QVBoxLayout


uygulama = QApplication(sys.argv)
pencere = QWidget()

python = QCheckBox("Python")
web = QCheckBox("Web")
veritabani = QCheckBox("Veritabani")
sonuc = QLabel()
buton = QPushButton("Secimleri Goster")


def goster():
    secilenler = []
    for ders in [python, web, veritabani]:
        if ders.isChecked():
            secilenler.append(ders.text())

    sonuc.setText(", ".join(secilenler) if secilenler else "Ders secilmedi")


buton.clicked.connect(goster)

kutu = QVBoxLayout()
for arac in [python, web, veritabani, buton, sonuc]:
    kutu.addWidget(arac)

pencere.setLayout(kutu)
pencere.show()
uygulama.exec_()
