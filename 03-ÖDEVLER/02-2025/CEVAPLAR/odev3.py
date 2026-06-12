class Öğrenci:
    ogrenci_ad = ""
    ogrenci_soyad = ""
    ogrenci_yas = 0
    
    def bilgi_goster(self):
        return "Öğrenci Bilgisi"


class Lisans_Öğrencisi(Öğrenci):
    def odev_notlar(self):
        odev_notlar = []
        sayac = 0
        while sayac < 6:
            try:
                odev_notu = int(input(f"{sayac + 1}. notu girin:"))
                
                if odev_notu < 0 or odev_notu > 100:
                    raise ValueError("Not 0 ile 100 arasında olmalıdır.")
                
                odev_notlar.append(odev_notu)
                sayac += 1
                
            except ValueError as e:
                if "invalid literal for int()" in str(e):
                    print("Bir sayı girin.")  
                else:
                    print(str(e)) 
            except Exception as e:
                print(f"Beklenmeyen hata: {str(e)}")

        return odev_notlar
    
    def vize_final_notlari(self):
        try:
            vize_notu = int(input("Vize notunu girin (0-100):"))
            if vize_notu < 0 or vize_notu > 100:
                raise ValueError("Vize notu 0 ile 100 arasında olmalıdır.")
            final_notu = int(input("Final notunu girin (0-100):"))
            if final_notu < 0 or final_notu > 100:
                raise ValueError("Final notu 0 ile 100 arasında olmalıdır.")
            return vize_notu, final_notu
        except ValueError as e:
            print("Lütfen geçerli bir sayı giriniz.")  
            return self.vize_final_notlari()  

    def notlari_goster(self):
        odev_notlar = self.odev_notlar()  
        vize_notu, final_notu = self.vize_final_notlari()  
        odev_hesapla=float(sum(odev_notlar))/float(len(odev_notlar))
        vize_final_hesapla=float(vize_notu*0.4)+float(final_notu*0.6)
        toplam_not=float(vize_final_hesapla*0.7)+float(odev_hesapla*0.3)
        return f"Ödevler: {', '.join(map(str, odev_notlar))}, Vize: {vize_notu}, Final: {final_notu}, Not:{float(toplam_not)}"
    

class Lisansüstü_Öğrencisi(Öğrenci):
    def odev_notlar(self):
        odev_notlar=[]
        try:
            for i in range(2):
                odev_notu = int(input(f"{i + 1}. ödev notunu girin (0-100):"))
                if odev_notu < 0 or odev_notu > 100:
                    raise ValueError("Not 0 ile 100 arasında olmalıdır.")
                odev_notlar.append(odev_notu)
        except ValueError as e:
            print("Lütfen geçerli bir sayı giriniz.")  
            return self.odev_notlar()  
        return odev_notlar
    def proje_sunumu(self):
        try:
            proje_sunumu = int(input("Proje sunumu notunu girin (0-100):"))
            if proje_sunumu < 0 or proje_sunumu > 100:
                raise ValueError("Proje sunumu notu 0 ile 100 arasında olmalıdır.")
            return proje_sunumu
        except ValueError as e:
            print("Lütfen geçerli bir sayı giriniz.")  
            return self.proje_sunumu()  
        
    def notlari_goster(self):
        odev_notlar = self.odev_notlar()  
        proje_sunumu = self.proje_sunumu() 
        genel_not = (float(sum(odev_notlar))*0.5)*0.5+(float(proje_sunumu*0.5))
        return f"Ödevler: {', '.join(map(str, odev_notlar))}, Proje Sunumu: {proje_sunumu}, Genel Not:{genel_not}"

secim=0


while secim!=1 and secim!=2:
    try:
        print("1-Lisans öğrencisi")
        print("2-Lisansüstü öğrencisi")
        secim = int(input("Seçim yapınız:"))
        
        if secim!=1 and secim!=2:
            raise ValueError("Lütfen 1 veya 2 sayısını giriniz.")  

    except ValueError as e:
        print("Lütfen 1 veya 2 sayısını giriniz.")  



if secim==1:
   
    ogrenci1 = Lisans_Öğrencisi()

    
    ogrenci1.ogrenci_ad = "Ahmet"
    ogrenci1.ogrenci_soyad = "Fırtına"
    ogrenci1.ogrenci_yas = 21
    print(ogrenci1.notlari_goster())  

elif secim==2:
    ogrenci2=Lisansüstü_Öğrencisi()
    ogrenci2.ogrenci_ad="Mehmet"
    ogrenci2.ogrenci_ad="Kasırga"
    ogrenci2.ogrenci_yas=27
    print(ogrenci2.notlari_goster())