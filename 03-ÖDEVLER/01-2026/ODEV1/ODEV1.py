import random

kutu_sayisi = 100
oyuncu = ["Ahmet", "Mehmet", "Deniz", "Meryem"]
konum = [0, 0, 0, 0]
ugurlu_sayi = [0, 0, 0, 0]
surpriz_hak = [False, False, False, False]

ugurlu_sayi[0] = random.randint(1, 6)
ugurlu_sayi[1] = random.randint(1, 6)
ugurlu_sayi[2] = random.randint(1, 6)
ugurlu_sayi[3] = random.randint(1, 6)
for i in range(4):
    print(f"{oyuncu[i]}'in ugurlu sayisi: {ugurlu_sayi[i]}")

surpriz_kutu = int(input("\nSurpriz kutu icin 2 basamakli sayi giriniz: "))
if surpriz_kutu < 10 or surpriz_kutu > 99: exit()

tur, kazanan = 0, -1
while kazanan == -1:
    tur += 1
    print(f"\nTUR: {tur}\n--------------------------")

    for i in range(4):
        print(f"{oyuncu[i]} oynuyor, konum: {konum[i]}")

        zar = random.randint(1, 6)
        print(f"{oyuncu[i]} zar atti: {zar}")
        konum[i] += zar
        if konum[i] > kutu_sayisi: konum[i] = kutu_sayisi
        print(f"{oyuncu[i]}'in yeni konumu: {konum[i]}")

        if konum[i] == surpriz_kutu and surpriz_hak[i] == False:
            surpriz_hak[i] = True
            print(f"{oyuncu[i]} surpriz kutuya geldi!")

        birlerBasamagi = konum[i] % 10
        onlarBasamagi = konum[i] // 10
        if birlerBasamagi == onlarBasamagi and konum[i] >= 10:
            konum[i] -= 5
            if konum[i] < 0: konum[i] = 0
            print(f"{oyuncu[i]} ceza aldi, yeni konum: {konum[i]}")

        if zar == ugurlu_sayi[i]:
            bonus_zar = random.randint(1, 6)
            print(f"{oyuncu[i]} ugurlu sayisini atti! |*| bonus zar: {bonus_zar}")
            konum[i] += bonus_zar
            if konum[i] > kutu_sayisi: konum[i] = kutu_sayisi
            print(f"{oyuncu[i]} yeni konum: {konum[i]}")

        if surpriz_hak[i] == True:
            bonus_zar = random.randint(1, 6)
            print(f"{oyuncu[i]} surpriz kutu bonusu kazandi! |#| bonus zar: {bonus_zar}")
            konum[i] += bonus_zar
            if konum[i] > kutu_sayisi: konum[i] = kutu_sayisi
            print(f"{oyuncu[i]} yeni konum: {konum[i]}")

        if konum[i] == kutu_sayisi:
            kazanan = i
            break
        print("**************************")

print("\n\n------------------------")
print(f"{oyuncu[kazanan]} KAZANDI! Tur: {tur}")