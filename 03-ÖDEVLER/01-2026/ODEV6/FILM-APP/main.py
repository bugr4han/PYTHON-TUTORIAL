import sys
import webbrowser
from pathlib import Path
import pandas as pd
from PyQt5 import QtWidgets, QtCore

class FilmOneri(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.resize(1500, 950)
        
        self.veri = pd.read_csv("HBO_Content.csv")
        
        self.turler = {
            "Action": "genres_Action_Adventure",
            "Comedy": "genres_Comedy",
            "Drama": "genres_Drama",
            "Horror": "genres_Horror",
            "Romance": "genres_Romance",
            "Thriller": "genres_Thriller",
            "Animation": "genres_Animation",
            "Documentary": "genres_Documentary",
            "Fantasy": "genres_Fantasy"
        }

        self.stil_yukle()
        self.arayuz()

    def arayuz(self):
        anaLayout = QtWidgets.QVBoxLayout()
        anaLayout.setContentsMargins(40, 30, 40, 30)
        anaLayout.setSpacing(18)

        baslik = QtWidgets.QLabel("HD.IMDB.FILM.CEHENNEMI.COM")
        baslik.setAlignment(QtCore.Qt.AlignCenter)
        baslik.setObjectName("baslik")
        anaLayout.addWidget(baslik)

        inputlar = QtWidgets.QHBoxLayout()
        self.yil = QtWidgets.QLineEdit()
        self.imdb = QtWidgets.QLineEdit()
        self.yil.setPlaceholderText("Min Yıl")
        self.imdb.setPlaceholderText("Min IMDB Puanı")
        inputlar.addWidget(self.yil)
        inputlar.addWidget(self.imdb)
        anaLayout.addLayout(inputlar)

        self.checkboxlar = {}
        turler_layout = QtWidgets.QHBoxLayout()
        turler_layout.setSpacing(100)
        for tur in self.turler:
            checkbox = QtWidgets.QCheckBox(tur)
            self.checkboxlar[tur] = checkbox
            turler_layout.addWidget(checkbox)
        anaLayout.addLayout(turler_layout)

        buton = QtWidgets.QPushButton("Filmleri Listele")
        buton.clicked.connect(self.listele)
        anaLayout.addWidget(buton)

        self.tablo = QtWidgets.QTableWidget()
        self.tablo.setColumnCount(4)
        self.tablo.setColumnWidth(0, 600)
        self.tablo.setColumnWidth(1, 123)
        self.tablo.setColumnWidth(2, 123)
        self.tablo.setColumnWidth(3, 701)
        self.tablo.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Fixed)
        self.tablo.setHorizontalHeaderLabels(["Film", "Yıl", "IMDB", "Türler"])
        self.tablo.verticalHeader().setVisible(False)
        self.tablo.setSelectionBehavior(QtWidgets.QTableWidget.SelectRows)
        self.tablo.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
        self.tablo.cellDoubleClicked.connect(self.sayfayi_ac)
        anaLayout.addWidget(self.tablo)

        bilgi = QtWidgets.QLabel("Filmleri İzlemek için film satırına iki kez tıklayın.")
        bilgi.setObjectName("bilgi")
        bilgi.setAlignment(QtCore.Qt.AlignCenter)
        anaLayout.addWidget(bilgi)

        sonuc_layout = QtWidgets.QHBoxLayout()
        self.ortalama = QtWidgets.QLabel("Ortalama IMDB: ?")
        self.medyan = QtWidgets.QLabel("Medyan IMDB: ?")
        self.ortalama.setAlignment(QtCore.Qt.AlignCenter)
        self.medyan.setAlignment(QtCore.Qt.AlignCenter)
        self.ortalama.setObjectName("istatistik")
        self.medyan.setObjectName("istatistik")
        sonuc_layout.addWidget(self.ortalama)
        sonuc_layout.addWidget(self.medyan)
        anaLayout.addLayout(sonuc_layout)

        self.setLayout(anaLayout)

    def listele(self):
        yil, imdb = self.girisleri_al()
        if yil is None:
            return
        
        secilenler = self.secilen_turleri_al()
        if not secilenler:
            QtWidgets.QMessageBox.warning(self, "Hata", "En az bir tür seçiniz.")
            return

        sonuc = self.filmleri_filtrele(yil, imdb, secilenler)
        if sonuc.empty:
            self.tablo.setRowCount(0)
            self.istatistik_sifirla()
            QtWidgets.QMessageBox.information(self, "Sonuç Yok", "Uygun film bulunamadı.")
            return
        else:
            self.tabloya_yaz(sonuc)
            self.istatistik_yaz(sonuc)

    def girisleri_al(self):
        try:
            yil = int(self.yil.text())
            imdb = float(self.imdb.text())
        except:
            QtWidgets.QMessageBox.warning(self, "Hata", "Yıl ve IMDB sayısal olmalıdır.")
            return None, None
        if yil > 2026 or yil < 1900:
            QtWidgets.QMessageBox.warning(self, "Hata", "Geçerli bir yıl giriniz.")
            return None, None
        if imdb < 0 or imdb > 10:
            QtWidgets.QMessageBox.warning(self, "Hata", "IMDB puanı 0 ile 10 arasında olmalıdır.")
            return None, None
        return yil, imdb

    def secilen_turleri_al(self):
        secilenler = []
        for tur, checkbox in self.checkboxlar.items():
            if checkbox.isChecked():
                secilenler.append(self.turler[tur])
        return secilenler

    def filmleri_filtrele(self, yil, imdb, secilenler):
        veri = self.veri.dropna(subset=["imdb_score"])
        sonuc = veri[
            (veri["year"] > yil) &
            (veri["imdb_score"] > imdb) &
            (veri[secilenler].sum(axis=1) > 0) # (veri[secilenler].sum(axis=1) == len(secilenler))
        ].copy()
        sonuc = sonuc.sort_values("imdb_score", ascending=False)

        sonuc["tur_yazisi"] = ""
        for satir, film in sonuc.iterrows():
            film_turleri = []
            for tur, sutun in self.turler.items():
                if film[sutun] == 1:
                    film_turleri.append(tur)
            sonuc.at[satir, "tur_yazisi"] = ", ".join(film_turleri)

        return sonuc

    def tabloya_yaz(self, sonuc):
        self.tablo.setRowCount(len(sonuc))
        for satir, (_, film) in enumerate(sonuc.iterrows()):
            bilgiler = [
                film["title"],
                film["year"],
                film["imdb_score"],
                film["tur_yazisi"]
            ]
            for sutun, bilgi in enumerate(bilgiler):
                self.tablo.setItem(satir, sutun, QtWidgets.QTableWidgetItem(str(bilgi)))

    def istatistik_yaz(self, sonuc):
        self.ortalama.setText(f"Ortalama IMDB: {sonuc['imdb_score'].mean():.2f}")
        self.medyan.setText(f"Medyan IMDB: {sonuc['imdb_score'].median():.2f}")

    def istatistik_sifirla(self):
        self.ortalama.setText("Ortalama IMDB: ?")
        self.medyan.setText("Medyan IMDB: ?")
    
    def stil_yukle(self):
        with open("style.qss", "r") as dosya:
            self.setStyleSheet(dosya.read())
    def sayfayi_ac(self, _satir, _sutun):
        html_yolu = Path(__file__).with_name("page.html").resolve()
        webbrowser.open(html_yolu.as_uri())

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    pencere = FilmOneri()
    pencere.show()
    sys.exit(app.exec_())