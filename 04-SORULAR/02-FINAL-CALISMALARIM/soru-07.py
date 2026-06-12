# ------------------------------------------------------------
# SORU 07 - PyQt ile Basit Pencere Tasarimi
# ------------------------------------------------------------
# PyQt kullanarak basit bir masaustu uygulamasi tasarlayiniz.
#
# Istenenler:
# - Bir pencere olusturunuz.
# - Pencerede bir QLabel, bir QLineEdit ve bir QPushButton bulunsun.
# - Kullanici metin kutusuna adini yazip butona bastiginda QLabel uzerinde
#   "Merhaba, <ad>" mesaji gorunsun.
# - Layout kullanarak arayuz elemanlarini duzenli yerlestiriniz.
# - Uygulama sinif yapisi ile yazilsin.

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit
from PyQt5.QtWidgets import QPushButton, QVBoxLayout


class Pencere(QWidget):
    def __init__(self):
        super().__init__()

        self.etiket = QLabel("Adinizi giriniz")
        self.metin = QLineEdit()
        self.buton = QPushButton("Goster")
        self.buton.clicked.connect(self.goster)

        kutu = QVBoxLayout()
        kutu.addWidget(self.etiket)
        kutu.addWidget(self.metin)
        kutu.addWidget(self.buton)
        self.setLayout(kutu)

    def goster(self):
        self.etiket.setText("Merhaba, " + self.metin.text())


uygulama = QApplication(sys.argv)
pencere = Pencere()
pencere.show()
uygulama.exec_()
