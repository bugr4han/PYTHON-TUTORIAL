import sys, random, sqlite3
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtCore import Qt, QTimer, QRect
from PyQt5.QtGui import QPixmap

W, H = 600, 720
DB = "score.db"

class Game(QWidget):
    # ---------- 1. KURULUM ----------
    def __init__(self, app):
        super().__init__()
        db_olustur()
        self.best = en_iyi_skor()
        self.app = app
        self.score = 0
        self.ticks = 0
        self.bullets = []
        self.meteors = []

        self.setWindowTitle("StarGuard")
        self.setFixedSize(W, H)

        self.ship_img   = QPixmap("assets/ship.png").scaled(84, 96, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.bullet_img = QPixmap("assets/bullet.png").scaled(48, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.meteor_img = QPixmap("assets/meteor.png").scaled(80, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation)

        self.ship_x, self.ship_y = W // 2 - 42, H - 120
        self.ship = self.nesne_olustur(self.ship_img, 84, 96, self.ship_x, self.ship_y)
        
        self.score_label = self.skor_paneli("SCORE", 5, self.score)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.guncelle)
        self.timer.start(30)

        self.setFocusPolicy(Qt.StrongFocus)

    def nesne_olustur(self, pixmap, w, h, x, y):
        lbl = QLabel(self)
        lbl.setPixmap(pixmap)
        lbl.resize(w, h)
        lbl.move(x, y)
        lbl.show()
        return lbl
    
    def nesne_sil(self, widget, lst, item=None):
        widget.hide()
        widget.deleteLater()
        lst.remove(item if item is not None else widget)

    def skor_paneli(self, title, y, value):
        lbl = QLabel(f"{title}: {value}", self)
        lbl.setGeometry(10, y, 200, 25)
        lbl.setStyleSheet("color: white; font-size: 15px;")
        return lbl

    # ---------- 2. KONTROL ----------
    def keyPressEvent(self, e):
        k = e.key()
        if k == Qt.Key_A:
            self.ship_x = max(0, self.ship_x - 20)
            self.ship.move(self.ship_x, self.ship_y)
        elif k == Qt.Key_D:
            self.ship_x = min(W - 84, self.ship_x + 20)
            self.ship.move(self.ship_x, self.ship_y)
        elif k == Qt.Key_Space:
            self.mermi_uret()

    # ---------- 3. OYUN DONGUSU ----------
    def guncelle(self):
        self.ticks += 1
        self.meteor_uret()
        self.mermi_ilerlet()
        self.meteor_ilerlet()
        self.vurus_kontrol()
        self.kaza_kontrol()

    def mermi_uret(self):
        yeni = self.nesne_olustur(self.bullet_img, 48, 60, self.ship_x + 18, self.ship_y - 60)
        self.bullets.append(yeni)

    def meteor_uret(self):
        if self.ticks % 50 == 0:
            m = self.nesne_olustur(self.meteor_img, 80, 80, random.randint(0, W - 80), -80)
            self.meteors.append([m, random.randint(3, 8)]) #m yani label, hız 

    def mermi_ilerlet(self):
        for bullet in self.bullets[:]:
            bullet.move(bullet.x(), bullet.y() - 16)
            if bullet.y() < -44:
                self.nesne_sil(bullet, self.bullets)

    def meteor_ilerlet(self):
        for meteor in self.meteors[:]:
            gorsel, hiz = meteor
            gorsel.move(gorsel.x(), gorsel.y() + hiz)
            if gorsel.y() > H:
                self.nesne_sil(gorsel, self.meteors, meteor)

    def vurus_kontrol(self):
        for bullet in self.bullets[:]:
            for meteor in self.meteors[:]:
                gorsel, hiz = meteor
                if self.carpisti_mi(bullet, gorsel):
                    self.nesne_sil(bullet, self.bullets)
                    self.nesne_sil(gorsel, self.meteors, meteor)
                    self.puan_ekle(10)
                    break

    @staticmethod
    def carpisti_mi(birinci, ikinci):
        birinci_kutu = QRect(birinci.x(), birinci.y(), birinci.width(), birinci.height())
        ikinci_kutu  = QRect(ikinci.x(), ikinci.y(), ikinci.width(), ikinci.height())
        return birinci_kutu.intersects(ikinci_kutu)

    def kaza_kontrol(self):
        for meteor in self.meteors:
            gorsel, hiz = meteor
            if self.carpisti_mi(self.ship, gorsel):
                self.oyunu_bitir()
                return
            
    def puan_ekle(self, n):
        self.score += n
        self.score_label.setText(f"SCORE: {self.score}")

    # ---------- 4. BITIS ----------
    def oyunu_bitir(self):
        self.timer.stop()
        skor_kaydet(self.score)
        self.hide()
        from result import ResultScreen
        self.result = ResultScreen(self.score, self.app)
        self.result.show()

def db_olustur():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS scores (val INTEGER)")
    con.commit()
    con.close()

def skor_kaydet(val):
    con = sqlite3.connect(DB)
    con.execute("INSERT INTO scores (val) VALUES (?)", (val,))
    con.commit()
    con.close()

def en_iyi_skor():
    con = sqlite3.connect(DB)
    en_yuksek = con.execute("SELECT MAX(val) FROM scores").fetchone()[0]
    con.close()
    return en_yuksek or 0

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = Game(app)
    game.show()
    sys.exit(app.exec_())