class Öğrenci:
    ogrenci_ad = ""
    ogrenci_soyad = ""
    ogrenci_yas = 0
    
    def bilgi_goster(self):
        return f"{self.ogrenci_ad} {self.ogrenci_soyad}, Yaş: {self.ogrenci_yas}"

class Lisans_Öğrencisi(Öğrenci):
    def notlar(self):
        notlar = []
        sayac = 0

        while sayac < 6:  # 6 ödev notu alacağız
            try:
                # Ödev notlarını alıyoruz
                sinav_notu = input(f"{sayac + 1}. ödev notunu girin (0-100):")
                sinav_notu = int(sinav_notu)
                
                if sinav_notu < 0 or sinav_notu > 100:
                    raise ValueError("Not 0 ile 100 arasında olmalıdır.")  # Hatalı not
                notlar.append(sinav_notu)
                sayac += 1
            except ValueError as e:
                print(f"Hata: {e}")
            except Exception as e:
                print(f"Beklenmeyen hata: {str(e)}")

        # Vize notunu alıyoruz
        try:
            vize_notu = input("Vize notunu girin (0-100):")
            vize_notu = int(vize_notu)
            
            if vize_notu < 0 or vize_notu > 100:
                raise ValueError("Vize notu 0 ile 100 arasında olmalıdır.")
            notlar.append(vize_notu)
        except ValueError as e:
            print(f"Hata: {e}")
        except Exception as e:
            print(f"Beklenmeyen hata: {str(e)}")

        # Final notunu alıyoruz
        try:
            final_notu = input("Final notunu girin (0-100):")
            final_notu = int(final_notu)
            
            if final_notu < 0 or final_notu > 100:
                raise ValueError("Final notu 0 ile 100 arasında olmalıdır.")
            notlar.append(final_notu)
        except ValueError as e:
            print(f"Hata: {e}")
        except Exception as e:
            print(f"Beklenmeyen hata: {str(e)}")

        return notlar
    
    def notlari_goster(self):
        notlar = self.notlar()
        return f"Ödevler, Vize ve Final Notları: {', '.join(map(str, notlar))}"
    
    def bilgi_goster(self):
        return super().bilgi_goster()

class Lisansüstü_Öğrencisi(Öğrenci):
    def notlar(self):
        notlar = []

        # 2 ödev ve proje sunumu alıyoruz
        try:
            for i in range(2):
                sinav_notu = input(f"{i+1}. ödev notunu girin (0-100):")
                sinav_notu = int(sinav_notu)
                
                if sinav_notu < 0 or sinav_notu > 100:
                    raise ValueError("Not 0 ile 100 arasında olmalıdır.")
                notlar.append(sinav_notu)
        except ValueError as e:
            print(f"Hata: {e}")
        except Exception as e:
            print(f"Beklenmeyen hata: {str(e)}")

        # Proje sunumu notunu alıyoruz
        try:
            proje_sunumu = input("Proje sunumu notunu girin (0-100):")
            proje_sunumu = int(proje_sunumu)
            
            if proje_sunumu < 0 or proje_sunumu > 100:
                raise ValueError("Proje sunumu notu 0 ile 100 arasında olmalıdır.")
            notlar.append(proje_sunumu)
        except ValueError as e:
            print(f"Hata: {e}")
        except Exception as e:
            print(f"Beklenmeyen hata: {str(e)}")

        return notlar
    
    def notlari_goster(self):
        notlar = self.notlar()
        return f"Ödevler ve Proje Sunumu Notları: {', '.join(map(str, notlar))}"
    
    def bilgi_goster(self):
        return super().bilgi_goster()

# Öğrenci Türünü Seçmek
ogrenci_turu = input("Lisans Öğrencisi (1) veya Lisansüstü Öğrencisi (2) seçin: ")

if ogrenci_turu == "1":
    ogrenci1 = Lisans_Öğrencisi()
elif ogrenci_turu == "2":
    ogrenci1 = Lisansüstü_Öğrencisi()
else:
    print("Geçersiz seçenek!")
    exit()

# Öğrencinin bilgilerini manuel olarak atıyoruz
ogrenci1.ogrenci_ad = input("Adınızı girin: ")
ogrenci1.ogrenci_soyad = input("Soyadınızı girin: ")
ogrenci1.ogrenci_yas = int(input("Yaşınızı girin: "))

# Öğrencinin bilgilerini ve notlarını gösterme
print(ogrenci1.bilgi_goster())  # Öğrenci bilgilerini ekrana yazdırır
print(ogrenci1.notlari_goster())  # Öğrencinin notlarını ekrana yazdırır
