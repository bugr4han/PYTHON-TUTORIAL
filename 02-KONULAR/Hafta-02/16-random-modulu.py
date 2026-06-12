import random

meyveler = ["elma", "armut", "muz", "çilek"]
kartlar = ["A", "K", "Q", "J"]

# random.random():
# 0.0 ile 1.0 arasında rastgele ondalıklı sayı üretir.
# 0.0 değeri gelebilir ama 1.0 değeri gelmez.
# Genelde yüzde, olasılık ve rastgele oran üretmek için kullanılır.
rastgele_ondalik_sayi = random.random()
print("random.random() ->", rastgele_ondalik_sayi)

# random.randint():
# Verilen iki sayı arasında rastgele tam sayı üretir.
# Başlangıç ve bitiş değeri sonuca dahildir.
# Yani randint(1, 10) ifadesinde 1 de 10 da gelebilir.
rastgele_tam_sayi = random.randint(1, 10)
print("random.randint(1, 10) ->", rastgele_tam_sayi)

# random.randrange():
# Belirli bir sayı aralığından rastgele seçim yapar.
# Adım değeri verilirse sadece o kurala uyan sayılar seçilir.
# Başlangıç değeri dahildir ama bitiş değeri dahil değildir.
# random.randrange(0, 20, 2) ifadesinde 0 gelebilir, 20 gelemez.
rastgele_cift_sayi = random.randrange(0, 20, 2)
print("random.randrange(0, 20, 2) ->", rastgele_cift_sayi)

# random.choice():
# Liste, demet veya string gibi yapılardan tek bir eleman seçer.
# En çok rastgele isim, renk, meyve veya kart seçerken kullanılır.
# Boş bir yapı verilirse hata oluşur.
rastgele_secilen_meyve = random.choice(meyveler)
print("random.choice(meyveler) ->", rastgele_secilen_meyve)

# random.sample():
# Bir listeden tekrar etmeden birden fazla eleman seçer.
# Aynı elemanın iki kez gelmesini istemediğimiz durumlarda kullanılır.
# Seçilecek eleman sayısı listedeki eleman sayısından büyük olamaz.
rastgele_iki_meyve = random.sample(meyveler, 2)
print("random.sample(meyveler, 2) ->", rastgele_iki_meyve)

# random.choices():
# Birden fazla eleman seçer ama aynı eleman tekrar gelebilir.
# Tekrarlı çekiliş veya rastgele çoklu seçim için uygundur.
# Bu yüzden aynı meyve birden fazla kez seçilebilir.
rastgele_uc_meyve = random.choices(meyveler, k=3)
print("random.choices(meyveler, k=3) ->", rastgele_uc_meyve)

# random.shuffle():
# Listenin elemanlarını yerinde karıştırır.
# Yeni bir liste oluşturmaz, var olan listenin sırasını değiştirir.
# Bu yüzden işlemden sonra eski sıra kaybolur.
random.shuffle(kartlar)
print("random.shuffle(kartlar) ->", kartlar)

# random.uniform():
# Verilen iki sayı arasında rastgele ondalıklı sayı üretir.
# randint() tam sayı verirken, uniform() ondalıklı sonuç verir.
# Sonuç alt ve üst sınıra çok yakın olabilir.
rastgele_ondalik_aralik = random.uniform(1, 5)
print("random.uniform(1, 5) ->", rastgele_ondalik_aralik)

# random.seed():
# Rastgele sayı üretimini kontrol etmek için başlangıç değeri belirler.
# Aynı seed tekrar verilirse aynı sayı dizisi yeniden oluşur.
# Bu özellik özellikle testlerde ve ders anlatımlarında çok kullanılır.
# Gerçekten rastgele değil, tekrar üretilebilir sonuçlar elde edilir.
random.seed(42)
seed_ile_uretilen_ilk_sayi = random.randint(1, 100)

random.seed(42)
seed_ile_tekrar_uretilen_sayi = random.randint(1, 100)

print("İlk sayı ->", seed_ile_uretilen_ilk_sayi)
print("Tekrar sayı ->", seed_ile_tekrar_uretilen_sayi)
