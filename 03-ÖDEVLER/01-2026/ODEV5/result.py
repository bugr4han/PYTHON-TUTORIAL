from PyQt5.QtWidgets import QWidget, QLabel, QPushButton
from PyQt5.QtCore import Qt

class ResultScreen(QWidget):
    def __init__(self, score, app):
        super().__init__()
        from main import en_iyi_skor
        self.app = app
        self.setWindowTitle("StarGuard")
        self.setFixedSize(400, 260)

        best = en_iyi_skor()
        mesaj = "YENI REKOR!" if score >= best > 0 else f"En Yuksek: {best}"

        self.yazi_olustur("GAME OVER", 40)
        self.yazi_olustur(str(score),  90)
        self.yazi_olustur(mesaj,       140)

        self.buton_olustur("Tekrar Oyna", 75,  self.tekrar_oyna)
        self.buton_olustur("Çık",       200, app.quit)

    def yazi_olustur(self, text, y):
        lbl = QLabel(text, self)
        lbl.setGeometry(0, y, 400, 30)
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("font-size: 20px;")

    def buton_olustur(self, text, x, fonksiyon):
        btn = QPushButton(text, self)
        btn.setGeometry(x, 200, 120, 36)
        btn.clicked.connect(fonksiyon)

    def tekrar_oyna(self):
        from main import Game
        self.game = Game(self.app)
        self.game.show()
        self.close()