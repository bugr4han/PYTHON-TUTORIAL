import random
def asal(x):
    sayi=2
    bulundu=0
    if x<2:
        return False
    
    for sayi in range(2,x):
        if x%sayi==0:
            return False
    return True

def zarAtma(x, sira, kazandi):
    kisiek = "Aslı'nın" if sira == "a" else "Barış'ın" if sira == "b" else "Ceyda'nın" if sira == "c" else "Deniz'in"
    kisi = "Aslı" if sira == "a" else "Barış" if sira == "b" else "Ceyda" if sira == "c" else "Deniz"
    zar=random.randint(1,6)
    print(kisiek+" sırası: "+kisi+" "+str(zar) + " attı. " + str(x) + ". Kareden " + str(x+zar) + ". Kareye ilerledi.")
    x+=zar
    if x>OYUNTOPLAMKARE:
        kazandi=True
    else:
        if x%5==0:
            if x<3:
                x=0
                print("İlerlediği kare 5'in katı olduğu için "+kisi+" 3 kare geriye gidecek. Lakin eksiye düşemeyeceği için 0'a gider.")
            else:
                print("İlerlediği kare 5'in katı olduğu için "+kisi+" 3 kare geriye gidecek. "+str(x)+". Kareden "+str(x-3)+". Kareye geriledi.")
                x-=3
        elif asal(x)==True:
            print(str(x)+" asal olduğundan bir zar daha attı.")
            x,kazandi = zarAtma(x,sira,kazandi)
    return x,kazandi

OYUNTOPLAMKARE = 100 
asliMevcutKare,barisMevcutKare,ceydaMevcutKare,denizMevcutKare=0,0,0,0
kazandi=False


while kazandi == False:
    asliMevcutKare,kazandi=zarAtma(asliMevcutKare,"a", kazandi)
    if kazandi:
        print("ASLI OYUNU BİRİNCİ TAMAMLADI.")
        break
    barisMevcutKare,kazandi=zarAtma(barisMevcutKare,"b", kazandi)
    if kazandi:
        print("BARIŞ OYUNU BİRİNCİ TAMAMLADI.") 
        break
    ceydaMevcutKare,kazandi=zarAtma(ceydaMevcutKare,"c", kazandi)
    if kazandi: 
        print("CEYDA OYUNU BİRİNCİ TAMAMLADI.")
        break
    denizMevcutKare,kazandi=zarAtma(denizMevcutKare,"d", kazandi)
    if kazandi: 
        print("DENİZ OYUNU BİRİNCİ TAMAMLADI.")
        break

        