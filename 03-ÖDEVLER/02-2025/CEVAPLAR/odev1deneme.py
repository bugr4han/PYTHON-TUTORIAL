import random

def asal(x):
    if x < 2:
        return False
    for sayi in range(2, x):
        if x % sayi == 0:
            return False
    return True

def zarAtma(x, sira, kazandi):
    kisiek = "Aslı'nın" if sira == "a" else "Barış'ın" if sira == "b" else "Ceyda'nın" if sira == "c" else "Deniz'in"
    kisi = "Aslı" if sira == "a" else "Barış" if sira == "b" else "Ceyda" if sira == "c" else "Deniz"
    zar = random.randint(1, 6)
    print(f"{kisiek} sırası: {kisi} {zar} attı. {x}. Kareden {x + zar}. Kareye ilerledi.")
    
    x += zar 
    if x >= OYUNTOPLAMKARE: 
        kazandi = True
        print(f"{kisi} kazandı!")
    else:
        if x % 5 == 0:
            if x < 3:
                x = 0
            else:
                x -= 3
        elif asal(x) == True:
            x,kazandi = zarAtma(x, sira, kazandi)
    return x, kazandi 

OYUNTOPLAMKARE = 15
asliMevcutKare, barisMevcutKare, ceydaMevcutKare, denizMevcutKare = 0, 0, 0, 0
kazandi = False

while kazandi == False:
    asliMevcutKare, kazandi = zarAtma(asliMevcutKare, "a", kazandi)
    if kazandi: break 
    
    barisMevcutKare, kazandi = zarAtma(barisMevcutKare, "b", kazandi)
    if kazandi: break  
    
    ceydaMevcutKare, kazandi = zarAtma(ceydaMevcutKare, "c", kazandi)
    if kazandi: break  
    
    denizMevcutKare, kazandi = zarAtma(denizMevcutKare, "d", kazandi)
    if kazandi: break 
