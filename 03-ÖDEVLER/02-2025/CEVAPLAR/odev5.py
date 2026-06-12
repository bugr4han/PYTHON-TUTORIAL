import sys
import random
from PyQt5 import QtWidgets

uygulama = QtWidgets.QApplication(sys.argv)


class MayinTarlasi(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__() 
        self.baslangic()  

    def baslangic(self):
        self.setWindowTitle("Ödev 5")  
        self.setGeometry(600, 300, 500, 600)  

        self.ana_alan = QtWidgets.QWidget() 
        self.setCentralWidget(self.ana_alan) 
        self.duzen = QtWidgets.QVBoxLayout(self.ana_alan)

        self.izgara_boyutu = 10  
        self.mayin_sayisi = 10  
        self.oyun_devam = False 
        self.acilan_hucre = 0  
        self.mayinlar = [] 

        self.izgara = []  
        for satir in range(self.izgara_boyutu):  
            yeni_satir = []  
            for sutun in range(self.izgara_boyutu):  
                yeni_satir.append(0)  
            self.izgara.append(yeni_satir)  

        self.butonlar = []
        for satir in range(self.izgara_boyutu): 
            yeni_satir = []  
            for sutun in range(self.izgara_boyutu):  
                yeni_satir.append(None)  
            self.butonlar.append(yeni_satir) 

        menu_alani = QtWidgets.QWidget() 
        menu_duzen = QtWidgets.QVBoxLayout(menu_alani) 

        yeni_buton = QtWidgets.QPushButton("Yeni Oyun") 
        yeni_buton.setFixedSize(150, 50)  
        yeni_buton.clicked.connect(self.oyun_baslat)  
        menu_duzen.addWidget(yeni_buton) 

        cikis_buton = QtWidgets.QPushButton("Çıkış")  
        cikis_buton.setFixedSize(150, 50)  
        cikis_buton.clicked.connect(QtWidgets.QApplication.quit)  
        menu_duzen.addWidget(cikis_buton)  

        self.duzen.addWidget(menu_alani)  
        self.show()  

    def oyun_baslat(self):
        self.oyun_devam = True  
        self.acilan_hucre = 0  
        self.mayinlar = []  

        for satir in range(self.izgara_boyutu):  
            for sutun in range(self.izgara_boyutu):  
                self.izgara[satir][sutun] = 0  

        for _ in range(self.mayin_sayisi):  
            x = random.randint(0, self.izgara_boyutu - 1)  
            y = random.randint(0, self.izgara_boyutu - 1)  
            while self.izgara[x][y] == -1:  
                x = random.randint(0, self.izgara_boyutu - 1)  
                y = random.randint(0, self.izgara_boyutu - 1)  
            self.izgara[x][y] = -1  
            self.mayinlar.append((x, y))  

        while self.duzen.count():  
            item = self.duzen.takeAt(0)  
            if item.widget():  
                item.widget().deleteLater()  

        oyun_alani = QtWidgets.QWidget()  
        oyun_duzen = QtWidgets.QVBoxLayout(oyun_alani)  

        self.mesaj = QtWidgets.QLabel("")  
        oyun_duzen.addWidget(self.mesaj)  

        izgara_alani = QtWidgets.QWidget()  
        izgara_duzen = QtWidgets.QGridLayout(izgara_alani)  

        for satir in range(self.izgara_boyutu):  
            for sutun in range(self.izgara_boyutu):  
                buton = QtWidgets.QPushButton("")  
                buton.setFixedSize(40, 40)  
                buton.setStyleSheet("background-color: gray")  
                buton.clicked.connect(lambda checked, x=satir, y=sutun: self.tiklama(x, y))  
                self.butonlar[satir][sutun] = buton  
                izgara_duzen.addWidget(buton, satir, sutun)  

        oyun_duzen.addWidget(izgara_alani)  
        self.duzen.addWidget(oyun_alani)  

    def tiklama(self, x, y):
        if not self.oyun_devam or self.izgara[x][y] == 1:
            return

        if self.izgara[x][y] == -1:
            self.oyun_devam = False  
            self.mesaj.setText("Oyunu kaybettiniz.")  
            for i, j in self.mayinlar:  
                self.butonlar[i][j].setStyleSheet("background-color: red")  
        else:
            self.izgara[x][y] = 1  
            self.acilan_hucre += 1  
            self.butonlar[x][y].setStyleSheet("background-color: green")  

            guvenli_hucreler = []  
            for satir in range(self.izgara_boyutu):  
                for sutun in range(self.izgara_boyutu):  
                    if self.izgara[satir][sutun] == 0:  
                        guvenli_hucreler.append((satir, sutun))  
            if guvenli_hucreler:  
                ek_hucreler = random.sample(guvenli_hucreler, min(4, len(guvenli_hucreler)))  
                for i, j in ek_hucreler:  
                    self.izgara[i][j] = 1  
                    self.acilan_hucre += 1  
                    self.butonlar[i][j].setStyleSheet("background-color: green")  

            if self.acilan_hucre == self.izgara_boyutu * self.izgara_boyutu - self.mayin_sayisi:
                self.oyun_devam = False  
                self.mesaj.setText("Tebrikler oyunu kazandınız!")  

pencere = MayinTarlasi()
sys.exit(uygulama.exec_())
