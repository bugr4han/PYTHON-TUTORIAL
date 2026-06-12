# Kullanıcıdan doğum yılı alan ve sadece sayısal girişlere izin veren, 
# hatalı (sayı olmayan) girişlerde try-except yapısıyla uyarı veren kod
# -----------------------------------------------------------------------------
while True:
    try:
        yili = int(input("Doğum yılınızı girin (1900 - 2025): "))
        if 1900 <= yili <= 2025:
            print(f"Girdiğiniz doğum yılı: {yili}")
            break
        else:
            print("Lütfen 1900 ile 2025 arasında bir yıl girin.")
    except ValueError:
        print("Hatalı giriş! Lütfen sadece sayı girin.")
    except Exception as e:
        print(f"Beklenmedik bir hata oluştu! ({e})")
# -----------------------------------------------------------------------------