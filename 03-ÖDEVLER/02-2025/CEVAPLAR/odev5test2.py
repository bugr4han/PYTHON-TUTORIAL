import sys
import random
from PyQt5 import QtWidgets

# Programı başlat (slayt 1: QApplication ile uygulama açılır)
uygulama = QtWidgets.QApplication(sys.argv)

# Mayın Tarlası oyunu için sınıf (slayt 6: sınıf yapısı)
class MayinTarlasi(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()  # Ana pencereyi hazırla (slayt 7)
        self.baslangic()  # Oyunun başlangıç ayarlarını yap (slayt 6: arayuz gibi)

    def baslangic(self):
        # Pencereyi ayarla (slayt 2)
        self.setWindowTitle("Ödev 5")  # Pencere başlığı
        self.setGeometry(600, 300, 500, 600)  # Pencere: x=600, y=300, genişlik=500, yükseklik=600

        # Ana alan oluştur (slayt 4: widget ve düzen)
        self.ana_alan = QtWidgets.QWidget()  # Ana ekran için boş bir alan
        self.setCentralWidget(self.ana_alan)  # Bu alanı pencerenin ortasına koy
        self.duzen = QtWidgets.QVBoxLayout(self.ana_alan)  # Dikey düzen: elemanlar üst üste

        # Oyun için değişkenler
        self.izgara_boyutu = 10  # 10x10 ızgara (100 hücre)
        self.mayin_sayisi = 10  # 10 mayın olacak
        self.oyun_devam = False  # Oyun henüz başlamadı
        self.acilan_hucre = 0  # Açılan hücre sayısı
        self.mayinlar = []  # Mayınların yerlerini tutacak

        # Izgara tablosu: 10x10, hepsi sıfır (kapalı hücre) (slayt 4: basit döngü)
        self.izgara = []  # Boş tablo
        for satir in range(self.izgara_boyutu):  # 10 satır
            yeni_satir = []  # Her satır için yeni liste
            for sutun in range(self.izgara_boyutu):  # 10 sütun
                yeni_satir.append(0)  # Her hücreye 0 koy (kapalı)
            self.izgara.append(yeni_satir)  # Satırı tabloya ekle

        # Buton tablosu: 10x10, hepsi None (slayt 4: basit döngü)
        self.butonlar = []  # Boş tablo
        for satir in range(self.izgara_boyutu):  # 10 satır
            yeni_satir = []  # Her satır için yeni liste
            for sutun in range(self.izgara_boyutu):  # 10 sütun
                yeni_satir.append(None)  # Her hücreye None koy
            self.butonlar.append(yeni_satir)  # Satırı tabloya ekle

        # Ana menüyü oluştur (slayt 3: butonlar)
        menu_alani = QtWidgets.QWidget()  # Menü için alan
        menu_duzen = QtWidgets.QVBoxLayout(menu_alani)  # Dikey düzen

        # Yeni Oyun butonu
        yeni_buton = QtWidgets.QPushButton("Yeni Oyun")  # Buton yazısı (slayt 3)
        yeni_buton.setFixedSize(150, 40)  # Buton boyutu: 150x40 piksel
        yeni_buton.clicked.connect(self.oyun_baslat)  # Tıklandığında oyun_baslat çalışır
        menu_duzen.addWidget(yeni_buton)  # Butonu menüye ekle

        # Çıkış butonu
        cikis_buton = QtWidgets.QPushButton("Çıkış")  # Buton yazısı
        cikis_buton.setFixedSize(150, 40)  # Aynı boyutta
        cikis_buton.clicked.connect(QtWidgets.QApplication.quit)  # Programı kapat (slayt 1)
        menu_duzen.addWidget(cikis_buton)  # Butonu menüye ekle

        self.duzen.addWidget(menu_alani)  # Menüyü ana ekrana ekle
        self.show()  # Pencereyi göster (slayt 2)

    def oyun_baslat(self):
        # Oyunu sıfırla
        self.oyun_devam = True  # Oyun başlasın
        self.acilan_hucre = 0  # Açılan hücreleri sıfırla
        self.mayinlar = []  # Mayın listesini boşalt

        # Izgarayı sıfırla: tüm hücreler kapalı (0)
        for satir in range(self.izgara_boyutu):  # Her satır
            for sutun in range(self.izgara_boyutu):  # Her sütun
                self.izgara[satir][sutun] = 0  # Hücreyi sıfır yap

        # Mayınları rastgele yerleştir
        for _ in range(self.mayin_sayisi):  # 10 mayın
            x = random.randint(0, self.izgara_boyutu - 1)  # Rastgele satır (0-9)
            y = random.randint(0, self.izgara_boyutu - 1)  # Rastgele sütun (0-9)
            while self.izgara[x][y] == -1:  # Eğer zaten mayın varsa
                x = random.randint(0, self.izgara_boyutu - 1)  # Yeni satır
                y = random.randint(0, self.izgara_boyutu - 1)  # Yeni sütun
            self.izgara[x][y] = -1  # Hücreye mayın koy
            self.mayinlar.append((x, y))  # Mayın yerini kaydet

        # Eski ekranı temizle
        while self.duzen.count():  # Düzende eleman varsa
            item = self.duzen.takeAt(0)  # İlk elemanı al
            if item.widget():  # Eğer widget’sa
                item.widget().deleteLater()  # Sil

        # Yeni oyun ekranı oluştur
        oyun_alani = QtWidgets.QWidget()  # Oyun için alan
        oyun_duzen = QtWidgets.QVBoxLayout(oyun_alani)  # Dikey düzen

        # Mesaj alanı (slayt 2: QLabel)
        self.mesaj = QtWidgets.QLabel("")  # Boş mesaj
        oyun_duzen.addWidget(self.mesaj)  # Mesajı ekle

        # Izgara alanı (slayt 4: QGridLayout)
        izgara_alani = QtWidgets.QWidget()  # Izgara için alan
        izgara_duzen = QtWidgets.QGridLayout(izgara_alani)  # Tablo düzeni

        # Izgara butonlarını oluştur
        for satir in range(self.izgara_boyutu):  # 10 satır
            for sutun in range(self.izgara_boyutu):  # 10 sütun
                buton = QtWidgets.QPushButton("")  # Boş buton (slayt 3)
                buton.setFixedSize(40, 40)  # 40x40 piksel
                buton.setStyleSheet("background-color: gray")  # Gri renk (kapalı)
                buton.clicked.connect(lambda checked, x=satir, y=sutun: self.tiklama(x, y))  # Tıklamada tiklama çalışır
                self.butonlar[satir][sutun] = buton  # Butonu kaydet
                izgara_duzen.addWidget(buton, satir, sutun)  # Butonu tabloya ekle

        oyun_duzen.addWidget(izgara_alani)  # Izgarayı oyun ekranına ekle
        self.duzen.addWidget(oyun_alani)  # Oyun ekranını ana ekrana ekle

    def tiklama(self, x, y):
        # Oyun bittiyse veya hücre açıksa hiçbir şey yapma
        if not self.oyun_devam or self.izgara[x][y] == 1:
            return

        # Mayına basıldıysa
        if self.izgara[x][y] == -1:
            self.oyun_devam = False  # Oyunu bitir
            self.mesaj.setText("Oyunu kaybettiniz.")  # Kaybetme mesajı (slayt 2)
            for i, j in self.mayinlar:  # Her mayın için
                self.butonlar[i][j].setStyleSheet("background-color: red")  # Kırmızı yap
        else:
            # Güvenli hücre aç
            self.izgara[x][y] = 1  # Hücreyi açık yap
            self.acilan_hucre += 1  # Açılan hücre sayısını artır
            self.butonlar[x][y].setStyleSheet("background-color: green")  # Yeşil yap

            # 4 ek güvenli hücre aç
            guvenli_hucreler = []  # Kapalı hücreleri topla
            for satir in range(self.izgara_boyutu):  # Her satır
                for sutun in range(self.izgara_boyutu):  # Her sütun
                    if self.izgara[satir][sutun] == 0:  # Hücre kapalıysa
                        guvenli_hucreler.append((satir, sutun))  # Listeye ekle
            if guvenli_hucreler:  # Kapalı hücre varsa
                ek_hucreler = random.sample(guvenli_hucreler, min(4, len(guvenli_hucreler)))  # 4 tane seç
                for i, j in ek_hucreler:  # Seçilen hücreler için
                    self.izgara[i][j] = 1  # Aç
                    self.acilan_hucre += 1  # Sayıyı artır
                    self.butonlar[i][j].setStyleSheet("background-color: green")  # Yeşil yap

            # Kazanma kontrolü
            if self.acilan_hucre == self.izgara_boyutu * self.izgara_boyutu - self.mayin_sayisi:
                self.oyun_devam = False  # Oyunu bitir
                self.mesaj.setText("Tebrikler oyunu kazandınız!")  # Kazanma mesajı

# Pencereyi başlat ve programı çalıştır (slayt 1)
pencere = MayinTarlasi()
sys.exit(uygulama.exec_())  # Olay döngüsü: kullanıcı tıklamalarını dinle