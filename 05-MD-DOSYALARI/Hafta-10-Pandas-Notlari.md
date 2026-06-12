# Hafta 10 - Pandas Notlari

Pandas, tablo seklindeki verilerle calismak icin kullanilir. SQL veya Excel tablosu gibi satir ve sutun mantigi vardir. Veri okuma, secme, filtreleme, temizleme, gruplama ve ozetleme islemlerinde kullanilir.

```python
import pandas as pd
```

Bu notlarda su tabloyu dusunelim:

```python
df = pd.DataFrame({
    "ad": ["Ali", "Ayse", "Mehmet"],
    "sinif": ["A", "A", "B"],
    "not": [80, 90, 70]
})
```

## 1. Series ve DataFrame

`Series`, tek boyutlu veri yapisidir. Tek sutun gibi dusunulebilir.

```python
notlar = pd.Series([80, 90, 70], index=["Ali", "Ayse", "Mehmet"])

print(notlar["Ali"])  # 80
print(notlar.mean())  # ortalama
```

`DataFrame`, iki boyutlu tablo yapisidir.

```python
df = pd.DataFrame({
    "ad": ["Ali", "Ayse", "Mehmet"],
    "sinif": ["A", "A", "B"],
    "not": [80, 90, 70]
})
```

## 2. Veri Inceleme

```python
print(df.head())      # ilk 5 satir
print(df.tail())      # son 5 satir
print(df.shape)       # satir ve sutun sayisi
print(df.columns)     # sutun adlari
print(df.index)       # index bilgisi
print(df.dtypes)      # veri tipleri
print(df.info())      # genel bilgi
print(df.describe())  # sayisal ozet
```

## 3. Secim ve Filtreleme

Sutun secme:

```python
print(df["ad"])
print(df[["ad", "not"]])
```

`loc`, isim/etiket ile secim yapar. `iloc`, sira numarasi ile secim yapar.

```python
df = pd.DataFrame(
    {"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, 90, 70]},
    index=["ogr1", "ogr2", "ogr3"]
)

print(df.loc["ogr1"])         # index adina gore satir
print(df.loc["ogr2", "not"])  # index ve sutun adina gore hucre
print(df.iloc[0])             # ilk satir
print(df.iloc[1, 1])          # 2. satir, 2. sutun
```

Kosullu secim:

```python
print(df[df["not"] >= 80])
print(df[(df["not"] >= 80) & (df["ad"] == "Ayse")])
```

## 4. Dosya Okuma ve Yazma

```python
df.to_csv("veriler.csv", index=False)
df = pd.read_csv("veriler.csv")
```

JSON:

```python
from io import StringIO

json_metin = df.to_json()
df = pd.read_json(StringIO(json_metin))
```

## 5. Temel Pandas Metotlari

| Metot | Ne Ise Yarar? | Ornek |
|---|---|---|
| `count()` | Bos olmayan degerleri sayar | `df["not"].count()` |
| `sum()` | Toplam alir | `df["not"].sum()` |
| `mean()` | Ortalama alir | `df["not"].mean()` |
| `median()` | Medyan degeri bulur | `df["not"].median()` |
| `max()` | En buyuk degeri bulur | `df["not"].max()` |
| `min()` | En kucuk degeri bulur | `df["not"].min()` |
| `std()` | Standart sapma hesaplar | `df["not"].std()` |
| `var()` | Varyans hesaplar | `df["not"].var()` |
| `aggregate()` / `agg()` | Birden fazla ozet islemi yapar | `df["not"].agg(["count", "mean", "max"])` |
| `sort_values()` | Sutuna gore siralar | `df.sort_values("not")` |
| `drop()` | Satir veya sutun siler | `df.drop("sinif", axis=1)` |
| `reset_index()` | Indexleri sifirlar | `df.reset_index(drop=True)` |
| `concat()` | Tablolari alt alta/yan yana ekler | `pd.concat([df1, df2])` |
| `merge()` | Ortak sutuna gore birlestirir | `pd.merge(df1, df2, on="id")` |
| `pivot()` | Tabloyu yeniden duzenler | `df.pivot(index="ad", columns="ders", values="not")` |
| `apply()` | Fonksiyon uygular | `df["not"].apply(lambda x: x + 5)` |

Kisa notlar:

```text
axis=0        = satir yonu
axis=1        = sutun yonu
inplace=True  = islemi mevcut DataFrame uzerinde kalici yapar
```

`append()` eski Pandas surumlerinde satir eklemek icin kullanilirdi. Yeni kullanimda `pd.concat()` tercih edilir.

```python
yeni_satir = pd.DataFrame({"ad": ["Can"], "sinif": ["A"], "not": [95]})
df = pd.concat([df, yeni_satir], ignore_index=True)
```

## 6. Gruplama ve Ozetleme

`groupby()`, veriyi bir sutuna gore gruplar.

```python
print(df.groupby("sinif")["not"].mean())
print(df.groupby("sinif")["not"].max())
print(df.groupby("sinif")["not"].agg(["count", "mean", "max", "min"]))
```

Korelasyon:

```python
df = pd.DataFrame({"ders_calisma": [1, 2, 3, 4], "not": [50, 60, 80, 90]})
print(df.corr())
```

## 7. Veri Temizleme

Bos degerler:

```python
df = pd.DataFrame({"ad": ["Ali", "Ayse", "Mehmet"], "not": [80, None, 70]})

print(df.isnull())
print(df.isnull().sum())
print(df.dropna())
print(df.fillna(0))
```

Hatali deger duzeltme:

```python
df.loc[df["not"] > 100, "not"] = 100
```

Tekrarli satirlar:

```python
print(df.duplicated())
print(df.drop_duplicates())
```

## 8. SQL ve Pandas Karsilastirma Tablosu

Asagidaki tablo, PDF'teki SQL-Pandas karsilastirma mantigina benzer sekilde hazirlanmistir. SQL tarafinda tablo adini `df`, Pandas tarafinda DataFrame adini yine `df` olarak dusunelim.

| SQL | Pandas | Aciklama |
|---|---|---|
| `SELECT * FROM df` | `df` | Tum tabloyu getirir. |
| `SELECT TOP 5 * FROM df` | `df.head(5)` | Ilk 5 satiri getirir. |
| `SELECT ad FROM df` | `df["ad"]` | Tek sutun getirir. |
| `SELECT ad, not FROM df` | `df[["ad", "not"]]` | Birden fazla sutun getirir. |
| `SELECT * FROM df WHERE sinif = 'A'` | `df[df["sinif"] == "A"]` | Sinifi A olanlari getirir. |
| `SELECT ad FROM df WHERE not >= 80` | `df.loc[df["not"] >= 80, "ad"]` | Notu 80 ve uzeri olanlarin adlarini getirir. |
| `SELECT DISTINCT sinif FROM df` | `df["sinif"].unique()` | Tekrarsiz sinif degerlerini getirir. |
| `SELECT * FROM df WHERE sinif = 'A' AND not >= 80` | `df[(df["sinif"] == "A") & (df["not"] >= 80)]` | Iki kosulun da dogru oldugu satirlari getirir. |
| `SELECT * FROM df WHERE sinif = 'A' OR not >= 90` | <code>df[(df["sinif"] == "A") &#124; (df["not"] >= 90)]</code> | Kosullardan en az biri dogruysa getirir. |
| `SELECT * FROM df WHERE sinif IN ('A', 'B')` | `df[df["sinif"].isin(["A", "B"])]` | Listedeki degerlere uyanlari getirir. |
| `SELECT * FROM df WHERE sinif NOT IN ('A')` | `df[~df["sinif"].isin(["A"])]` | Listedeki degerler disindakileri getirir. |
| `SELECT * FROM df ORDER BY not` | `df.sort_values("not")` | Nota gore kucukten buyuge siralar. |
| `SELECT * FROM df ORDER BY not DESC` | `df.sort_values("not", ascending=False)` | Nota gore buyukten kucuge siralar. |
| `SELECT sinif, COUNT(*) FROM df GROUP BY sinif` | `df.groupby("sinif").size()` | Her sinifta kac kayit oldugunu bulur. |
| `SELECT sinif, AVG(not) FROM df GROUP BY sinif` | `df.groupby("sinif")["not"].mean()` | Siniflara gore not ortalamasi alir. |
| `SELECT sinif, MAX(not), MIN(not) FROM df GROUP BY sinif` | `df.groupby("sinif")["not"].agg(["max", "min"])` | Her sinif icin en yuksek ve en dusuk notu bulur. |
| `HAVING COUNT(*) > 1` | `df.groupby("sinif").filter(lambda g: len(g) > 1)` | Gruplanmis veriyi grup buyuklugune gore filtreler. |
| `UNION ALL` | `pd.concat([df1, df2])` | Tablolari alt alta ekler. |
| `INSERT INTO df VALUES (...)` | `pd.concat([df, yeni_satir], ignore_index=True)` | Yeni satir ekler. |
| `DELETE FROM df WHERE not < 70` | `df.drop(df[df["not"] < 70].index)` | Kosula uyan satirlari siler. |
| `UPDATE df SET not = 100 WHERE not > 100` | `df.loc[df["not"] > 100, "not"] = 100` | Kosula uyan degeri gunceller. |
| `JOIN` | `pd.merge(df1, df2, on="id")` | Ortak sutuna gore iki tabloyu birlestirir. |

Kisa isaretler:

```text
SQL AND  = Pandas &
SQL OR   = Pandas |
SQL NOT  = Pandas ~
SQL IN   = Pandas isin()
ORDER BY = sort_values()
GROUP BY = groupby()
JOIN     = merge()
UNION    = concat()
DELETE   = drop()
```

## 9. Alistirma: SQL'den Pandas'a

Asagidaki SQL sorgusunu Pandas ile yazalim.

```sql
SELECT sinif, MAX(not) AS en_yuksek_not
FROM df
WHERE not >= 70
GROUP BY sinif
ORDER BY en_yuksek_not DESC;
```

Bu sorgu sunu yapar:

```text
1. Notu 70 ve uzeri olanlari secer.
2. Veriyi siniflara gore gruplar.
3. Her sinif icin en yuksek notu bulur.
4. Sonucu en yuksek nota gore buyukten kucuge siralar.
```

Pandas cevabi:

```python
print(
    df[df["not"] >= 70]
    .groupby("sinif")["not"]
    .max()
    .sort_values(ascending=False)
)
```

## 10. Kisa Ozet

```text
pd.Series([...])                  = tek boyutlu veri
pd.DataFrame({...})               = tablo olusturur
df.head(), df.tail()              = ilk/son satirlar
df.shape                          = satir ve sutun sayisi
df.columns, df.index              = sutunlar ve indexler
df.info(), df.describe()          = genel bilgi ve sayisal ozet
df["sutun"]                       = tek sutun secme
df[["a", "b"]]                    = coklu sutun secme
df.loc[...]                       = isim/etiket ile secim
df.iloc[...]                      = sira numarasi ile secim
df[df["not"] >= 80]               = filtreleme
df["sutun"].unique()              = tekrarsiz degerler
df["sutun"].isin([...])           = listedeki degerlere gore filtreleme
pd.read_csv("dosya.csv")          = CSV okuma
df.to_csv("dosya.csv")            = CSV yazma
df["not"].agg([...])              = coklu ozet
df.groupby("sinif")["not"].mean() = gruplama
df.sort_values("not")             = siralama
df.drop(..., axis=1)              = silme
df.reset_index(drop=True)         = index sifirlama
pd.concat([df1, df2])             = tablo ekleme
pd.merge(df1, df2, on="id")       = ortak sutunla birlestirme
df.isnull().sum()                 = bos deger sayisi
df.dropna(), df.fillna(0)         = bos veri temizleme
df.duplicated()                   = tekrar kontrolu
df.drop_duplicates()              = tekrarlari silme
df.pivot(...)                     = tabloyu yeniden duzenleme
df.apply(...)                     = fonksiyon uygulama
```
