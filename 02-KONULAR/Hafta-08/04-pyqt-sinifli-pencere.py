# ------------------------------------------------------------
# 4) SINIF KULLANARAK PENCERE TASARIMI
# ------------------------------------------------------------
# Arayuz buyudukce widgetlari bir sinif icinde toplamak kodu daha okunur hale getirir.

from PyQt5 import QtWidgets

class Pencere(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 200, 400, 450)
        self.arayuz()

    def tikla(self):
        self.sayi = self.sayi + 1
        self.etiket1.setText("Butona " + str(self.sayi) + " kez tiklandi")

    def arayuz(self):
        self.etiket1 = QtWidgets.QLabel(self)
        self.etiket1.setText("Ornek")
        self.etiket1.move(100, 50)

        buton = QtWidgets.QPushButton(self)
        buton.setText("Buton 1")
        buton.move(100, 125)

        yatay = QtWidgets.QHBoxLayout()
        self.setLayout(yatay)

        self.sayi = 0
        buton.clicked.connect(self.tikla)
        self.show()


uyg = QtWidgets.QApplication([])
pencere = Pencere()
uyg.exec_()