# 14. Sıfıra bölme (ZeroDivisionError) ve geçersiz veri (ValueError) hatalarını yöneten güvenli bir try-except işlem bloğu kurun.

class Hesaplamalar:
    @staticmethod
    def bol(a, b):
        try:
            #islem = float(a / b) # TypeError
            a = float(a)
            b = float(b)
            islem = a / b
            print(islem)
        except ZeroDivisionError as e:
            print(f"Sıfıra Bölme Hatası! {e}")
        except ValueError as e:
            print(f"Geçersiz Veri Hatası! {e}")
        except TypeError as e:
            print(f"Tür Hatası! {e}")
        except Exception as e:
            print(f"Beklenmedik bir hata! {e}")
        finally:
            print("bitti.")

Hesaplamalar.bol(5,2)
Hesaplamalar.bol(5,0)
Hesaplamalar.bol("a",2)