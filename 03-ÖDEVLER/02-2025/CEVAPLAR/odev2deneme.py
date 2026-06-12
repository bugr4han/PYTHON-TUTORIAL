import string

sifreli_metin = "Aupf zrjelg trzfhtl vz nibbg vs Ybnhlypxl thzlf Ybnhlypxl vz n zgfyl bm evyl csnfvut nntr aehqpgpbunsyf ponynjglepmlq il h qbanrva jehjs goevhnu wevplqbehysl nrurynark ylilyz gbeu ohflq nntrwyhl nepq inzrk zvilzlaa nuq wryzhalaa qlnau vs aul csnfry ponynjgle Tbzg ybnhlypxlf hel ohflq va h upto shaanzl unyehgpil elssrjgpan gor pamybrupl bm ghosrabw evyl csnfvut nntrz fbpo nz Qbanrvaz nuq Kehtvaz Evtbr duppo vz nu NZPPV inzrk thzl gona ebaz vu gletvuns by gletvuns rthsnaby vz pvazvkryrk gor mbyryhuale hak gor untrznrr vs aul tlayr dvau kryvcnavcr nntrz zpeybyvut aul ponynjgle vs Ybnhl by fwepgl ohflq nehcovjf"
sifreli_metin = sifreli_metin.lower()

ingilizce_genel_kelimeler = set([
    "and", "of", "a", "to", "in", "pencil", "table", "it", "he", "she", "you", "was", "the", "be",
    "on", "with", "as", "his", "at", "by", "an", "this", "have", "secret"
])

def numaraya_cevir(x):
    return ord(x) - ord('a')

def harfe_cevir(x):
    return chr(x + ord('a'))

def coz(sifreli_metin, kaydirma):
    cozulmus_metin = list(sifreli_metin)  # Orijinal diziyi korumak için liste yapıyoruz
    harfler = [harf for harf in sifreli_metin if harf.isalpha()]  # Sadece harfleri alıyoruz
    kaydirma1 = numaraya_cevir(kaydirma[0])
    kaydirma2 = numaraya_cevir(kaydirma[1])

    for i in range(len(harfler)):
        numara = numaraya_cevir(harfler[i])
        if i % 2 == 0:
            kaydirilmis_numara = (numara - kaydirma1) % 26
        else:
            kaydirilmis_numara = (numara - kaydirma2) % 26
        harfler[i] = harfe_cevir(kaydirilmis_numara)

    # Yeni metni oluştur
    harf_index = 0
    for i in range(len(cozulmus_metin)):
        if cozulmus_metin[i].isalpha():
            cozulmus_metin[i] = harfler[harf_index]
            harf_index += 1

    return ''.join(cozulmus_metin)

def kelime_iceriyor_mu(cozulmus_metin):
    sayac = sum(1 for kelime in cozulmus_metin.split() if kelime in ingilizce_genel_kelimeler)
    return sayac >= 15

def kombinasyonlar(sifreli_metin):
    for i in string.ascii_lowercase:
        for j in string.ascii_lowercase:
            key = i + j
            cozulmus_metin = coz(sifreli_metin, key)
            if kelime_iceriyor_mu(cozulmus_metin):
                print(f"Anahtar: {key}")
                print(f"Çözülen Metin:\n{cozulmus_metin}")
                return cozulmus_metin

cozulmus_metin = kombinasyonlar(sifreli_metin)
