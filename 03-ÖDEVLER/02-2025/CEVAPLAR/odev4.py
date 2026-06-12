import random
import sqlite3

vt = sqlite3.connect('tablo.db')
imlec = vt.cursor()

imlec.execute('''DROP TABLE IF EXISTS tablo''')
imlec.execute('''CREATE TABLE tablo (id INTEGER PRIMARY KEY, x1 INTEGER, y1 INTEGER, x2 INTEGER, y2 INTEGER)''')

for no in range(1, 101):
    while True:
        x1 = random.randint(1, 999)
        x2 = random.randint(1, 1000)
        if x1 <= x2 and (x2 - x1) <= 100: 
            break
    
    while True:
        y1 = random.randint(1, 999)
        y2 = random.randint(1, 1000)
        if y1 <= y2 and (y2 - y1) <= 100:  
            break
    
    imlec.execute("INSERT INTO tablo VALUES (?, ?, ?, ?, ?)", 
                  (no, x1, y1, x2, y2))

vt.commit()

imlec.execute("SELECT * FROM tablo")
noktalar = imlec.fetchall()

kesisenler = []
kapsayanlar = []
temas_yok = []

for i in range(100):
    dikdortgen_id, a1, a2, b1, b2 = noktalar[i]
    kesisme_sayisi = 0  
    
    for j in range(100):
        if i == j: 
            continue
            
        karsilastirma_id, c1, c2, d1, d2 = noktalar[j]
        
        x_ortusme = False
        y_ortusme = False
        
        if a1 <= d1 and b1 >= c1:
            x_ortusme = True
        
        if a2 <= d2 and b2 >= c2:
            y_ortusme = True
        
       
        if x_ortusme and y_ortusme:
            kesisme_sayisi += 1
            kesisenler.append((dikdortgen_id, karsilastirma_id, 
                               a1, a2, b1, b2,
                               c1, c2, d1, d2))
            
            
            kapsama_var = True
            if a1 < c1:  
                kapsama_var = False
            if b1 > d1:  
                kapsama_var = False
            if a2 < c2:  
                kapsama_var = False
            if b2 > d2:  
                kapsama_var = False
            
            if kapsama_var:
                kapsayanlar.append((dikdortgen_id, karsilastirma_id, 
                                    a1, a2, b1, b2,
                                    c1, c2, d1, d2))
    
    if kesisme_sayisi == 0:
        temas_yok.append((dikdortgen_id, a1, a2, b1, b2))

print("Kesişen Dikdörtgen Çiftleri:")
gorulenler = set()
for cift in kesisenler:
    id1, id2 = cift[0], cift[1]
    if (id1, id2) not in gorulenler and (id2, id1) not in gorulenler:
        gorulenler.add((id1, id2))
        print(f"{id1} id'li ({cift[2]}, {cift[4]}) - ({cift[3]}, {cift[5]}) dikdörtgeni ile "
              f"{id2} id'li ({cift[6]}, {cift[8]}) - ({cift[7]}, {cift[9]}) dikdörtgeni kesişmektedir.")

print("\nKapsanan Dikdörtgenler:")
for kapsanan in kapsayanlar:
    print(f"{kapsanan[0]} id'li ({kapsanan[2]}, {kapsanan[4]}) - ({kapsanan[3]}, {kapsanan[5]}) dikdörtgeni, "
          f"{kapsanan[1]} id'li ({kapsanan[6]}, {kapsanan[8]}) - ({kapsanan[7]}, {kapsanan[9]}) dikdörtgeni tarafından kapsanmaktadır.")

print("\nTemas Etmeyen Dikdörtgenler:")
for tek in temas_yok:
    print(f"{tek[0]} id'li ({tek[1]}, {tek[3]}) - ({tek[2]}, {tek[4]}) dikdörtgeni hiçbir dikdörtgen ile temas etmemektedir.")


vt.close()