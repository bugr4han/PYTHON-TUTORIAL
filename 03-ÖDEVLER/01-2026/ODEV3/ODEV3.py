class tersCevir:
    def islem(metin):
        return metin[::-1]

class sifrele:
    def kaydir(tersMetin, miktar):
        sonuc = ""
        for harf in tersMetin:
            if harf.isalpha():
                taban = ord('A') if harf.isupper() else ord('a')
                sira = (ord(harf) - taban + miktar) % 26
                sonuc += chr(taban + sira) # A B C D
            else:
                sonuc += harf
        return sonuc

class desifrele:
    def tumCozumler(sifreliMetin):
        print(f"\nAnahtarlar\tTers Metin\t\tDüz Metin")
        for i in range(26):
            cozum = sifrele.kaydir(sifreliMetin, -i)
            print(f"Key {i:02}\t\t{cozum}\t\t{tersCevir.islem(cozum)}")

def main():
    while True:
        match input("\n1 - Şifrele\n2 - Şifre Çöz\n3 - Çıkış\nSeçim: "):
            case "1":
                metin = input("Metin: ")
                miktar = int(input("Kaydırma Miktarı: "))
                tersMetin = tersCevir.islem(metin)
                sifreliMetin = sifrele.kaydir(tersMetin, miktar)
                print(f"\nTers\t: {tersMetin}\nŞifreli\t: {sifreliMetin}")
            case "2":
                sifreliMetin = input("Şifreli Metin: ")
                desifrele.tumCozumler(sifreliMetin)
            case "3":
                break
            case _:
                print("Hatalı Seçim!")
main()