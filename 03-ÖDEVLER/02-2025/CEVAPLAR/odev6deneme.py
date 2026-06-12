import pandas as pd
import tkinter as tk
from tkinter import ttk, scrolledtext
from statistics import median

# Veri setini yükle
try:
    df = pd.read_csv('hbo_content.csv')
except FileNotFoundError:
    print("hbo_content.csv dosyası bulunamadı. Lütfen dosyanın doğru dizinde olduğundan emin olun.")
    exit()

# Sütun adlarını kontrol et
beklenen_sutunlar = ['title', 'year', 'imdb_score']
mevcut_sutunlar = df.columns.tolist()
for sutun in beklenen_sutunlar:
    if sutun not in mevcut_sutunlar:
        print(f"Hata: '{sutun}' sütunu veri setinde bulunamadı. Mevcut sütunlar: {mevcut_sutunlar}")
        exit()

# Veri setini temizle ve hazırla
df = df.dropna(subset=beklenen_sutunlar)  # Kritik verileri eksik satırları kaldır
df['year'] = df['year'].astype(int)  # Yıl sütununu tam sayıya çevir
df['imdb_score'] = df['imdb_score'].astype(float)  # IMDb puanını ondalıklı sayıya çevir

# Benzersiz türleri çıkar
def benzersiz_turler_al():
    turler = []
    for sutun in df.columns:
        if sutun.startswith('genres_'):
            # Tür adını temizle (örneğin, genres_Action_Adventure -> Action Adventure)
            tur_adi = sutun.replace('genres_', '').replace('_', ' ')
            turler.append(tur_adi)
    return sorted(turler)

benzersiz_turler = benzersiz_turler_al()

# Kullanıcı girdilerine göre filmleri filtrele
def filmleri_filtrele():
    min_yil = yil_girisi.get()
    min_puan = puan_girisi.get()
    secili_turler = [tur for tur, degisken in tur_degiskenleri.items() if degisken.get()]
    
    # Girdileri doğrula
    try:
        min_yil = int(min_yil)
        min_puan = float(min_puan)
    except ValueError:
        sonuc_metni.delete(1.0, tk.END)
        sonuc_metni.insert(tk.END, "Lütfen yıl ve IMDb puanı için geçerli sayılar girin.")
        return
    
    if not secili_turler:
        sonuc_metni.delete(1.0, tk.END)
        sonuc_metni.insert(tk.END, "Lütfen en az bir tür seçin.")
        return
    
    # Veri çerçevesini filtrele
    filtrelenmis_df = df[df['year'] >= min_yil]
    filtrelenmis_df = filtrelenmis_df[filtrelenmis_df['imdb_score'] >= min_puan]
    
    # Türlerle filtreleme
    def secili_tur_var_mi(satir):
        for tur in secili_turler:
            sutun_adi = 'genres_' + tur.replace(' ', '_')
            if sutun_adi in satir.index and satir[sutun_adi] == 1:
                return True
        return False
    
    filtrelenmis_df = filtrelenmis_df[filtrelenmis_df.apply(secili_tur_var_mi, axis=1)]
    
    # Önceki sonuçları temizle
    sonuc_metni.delete(1.0, tk.END)
    
    if filtrelenmis_df.empty:
        sonuc_metni.insert(tk.END, "Kriterlere uyan film bulunamadı.")
        istatistik_etiket.config(text="Ortalama IMDb: Yok\nMedyan IMDb: Yok")
        return
    
    # Sonuçları göster
    for _, satir in filtrelenmis_df.iterrows():
        platformlar = []
        for sutun in df.columns:
            if sutun.startswith('platforms_') and satir[sutun] == 1:
                platform_adi = sutun.replace('platforms_', '').replace('_', ' ').title()
                platformlar.append(platform_adi)
        platformlar_str = ", ".join(platformlar) if platformlar else "Bilinmiyor"
        
        # Filmin türlerini*.
        film_turleri = [tur for tur in benzersiz_turler if satir.get('genres_' + tur.replace(' ', '_'), 0) == 1]
        turler_str = ", ".join(film_turleri) if film_turleri else "Bilinmiyor"
        
        sonuc_metni.insert(tk.END, f"Başlık: {satir['title']}\nYıl: {satir['year']}\nIMDb Puanı: {satir['imdb_score']}\nTürler: {turler_str}\nPlatformlar: {platformlar_str}\n\n")
    
    # İstatistikleri hesapla
    ortalama_puan = filtrelenmis_df['imdb_score'].mean()
    medyan_puan = median(filtrelenmis_df['imdb_score'])
    istatistik_etiket.config(text=f"Ortalama IMDb: {ortalama_puan:.2f}\nMedyan IMDb: {medyan_puan:.2f}")

# Grafiksel arayüzü oluştur
pencere = tk.Tk()
pencere.title("Film Öneri Uygulaması")
pencere.geometry("800x600")

# Minimum Yıl
tk.Label(pencere, text="Minimum Çıkış Yılı:").pack(pady=5)
yil_girisi = tk.Entry(pencere)
yil_girisi.pack()

# Minimum IMDb Puanı
tk.Label(pencere, text="Minimum IMDb Puanı (0-10):").pack(pady=5)
puan_girisi = tk.Entry(pencere)
puan_girisi.pack()

# Tür Seçimi
tk.Label(pencere, text="Türleri Seçin:").pack(pady=5)
tur_cercevesi = ttk.Frame(pencere)
tur_cercevesi.pack(fill=tk.BOTH, padx=10, pady=5)
tur_degiskenleri = {}
for i, tur in enumerate(benzersiz_turler):
    degisken = tk.BooleanVar()
    tur_degiskenleri[tur] = degisken
    tk.Checkbutton(tur_cercevesi, text=tur, variable=degisken).grid(row=i//5, column=i%5, padx=5, pady=5, sticky="w")

# Filtreleme Düğmesi
tk.Button(pencere, text="Filmleri Bul", command=filmleri_filtrele).pack(pady=10)

# Sonuç Gösterimi
sonuc_metni = scrolledtext.ScrolledText(pencere, height=15, width=80, wrap=tk.WORD)
sonuc_metni.pack(padx=10, pady=5)

# İstatistik Gösterimi
istatistik_etiket = tk.Label(pencere, text="Ortalama IMDb: Yok\nMedyan IMDb: Yok")
istatistik_etiket.pack(pady=5)

# Arayüzü başlat
pencere.mainloop()