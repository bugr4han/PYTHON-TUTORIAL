# ------------------------------------------------------------
# 1) PYQT TEMELLERI
# ------------------------------------------------------------
# Python ile grafiksel arayuz gelistirmek mumkundur.
# PyQt ile bir arayuzun omurgasi uc adimda kurulur:
# 1. QApplication nesnesi olusturulur.
# 2. QWidget ile pencere hazirlanir.
# 3. show() ve exec_() ile pencere gorunur hale getirilir.

from PyQt5 import QtWidgets
uyg = QtWidgets.QApplication([])  # Parametre verilmeyecek olsa bile [] kullanilir.
pencere = QtWidgets.QWidget()
pencere.setWindowTitle("Python")
pencere.setGeometry(100, 200, 400, 200)  # x, y, genislik, yukseklik
pencere.show()
uyg.exec_()