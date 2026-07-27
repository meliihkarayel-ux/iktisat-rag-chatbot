# İktisat Ders Asistanı — Yerel RAG Chatbot

Microsoft Foundry Local ile tamamen **çevrimdışı** çalışan, iktisat ders notlarından **kaynak göstererek** cevap veren bir soru-cevap asistanı.

> Microsoft Türkiye CSU Summer School 2026 programı kapsamında geliştirilmiştir.
> Geliştiren: Melih Berkin Karayel (İktisat öğrencisi)

## Ne Yapar?

Bilgisayarında bulunan iktisat notlarını (txt dosyaları) tarar, sorduğun soruya
anlamca en yakın paragrafları bulur ve yerel bir dil modeline bu paragrafları
vererek kaynaklı bir cevap ürettirir. **İnternet bağlantısı gerekmez** — model,
veritabanı ve tüm hesaplama kendi bilgisayarında çalışır.

Örnek:

```
Soru: Merkez bankasi faiz artirinca ekonomide ne olur?
Cevap: Bankaların fonlama maliyeti artar ve kredi faizleri yükselir. Bu da
tüketim ve yatırım harcamalarını azaltır ve toplam talep daralır, enflasyon
üzerindeki baskı hafifler. (Kaynak: para-politikasi.txt)
```

## Nasıl Çalışır? (RAG Mimarisi)

1. **Ingestion** (`hafta3.py`): `belgeler/` klasöründeki txt dosyaları paragraflara
   bölünür, her paragraf embedding modeliyle vektöre çevrilir ve SQLite
   veritabanına (`bilgi.db`) kaydedilir.
2. **Retrieve**: Kullanıcının sorusu da vektöre çevrilir; kosinüs benzerliği ile
   veritabanındaki en ilgili 3 paragraf bulunur.
3. **Eşik kontrolü**: En iyi benzerlik puanı 0.45'in altındaysa model hiç
   çağrılmaz, "notlarımda bilgi bulamadım" cevabı verilir (uydurma önleme).
4. **Augment + Generate**: İlgili paragraflar sistem talimatıyla birlikte sohbet
   modeline verilir; model yalnızca bu bağlamı kullanarak cevap üretir ve kaynak
   dosyayı belirtir.

## Kullanılan Teknolojiler

| Bileşen | Teknoloji |
|---------|-----------|
| Yerel LLM çalıştırma | Microsoft Foundry Local SDK (Windows) |
| Sohbet modeli | qwen2.5-7b |
| Embedding modeli | qwen3-embedding-0.6b |
| Veritabanı | SQLite (Python yerleşik sqlite3) |
| Dil | Python 3.13 |

## Kurulum ve Çalıştırma

Gereksinimler: Windows, Python 3.11+, ~8 GB boş disk (modeller için), 16 GB+ RAM önerilir.

```
pip install foundry-local-sdk-winml openai

# 1) Bilgi bankasini olustur (belgeler/ klasorundeki txt'leri isler)
python hafta3.py

# 2) Chatbot'u baslat
python hafta4.py
```

İlk çalıştırmada modeller otomatik indirilir (tek seferlik). Kendi notlarını
kullanmak için `belgeler/` klasörüne txt dosyalarını koyup `hafta3.py`'yi
yeniden çalıştırman yeterli.

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `app.py` | Foundry Local kurulum testi ("Hello Model") |
| `hafta2.py` | Embedding + benzerlik araması + SQLite öğrenme alıştırması |
| `hafta3.py` | Veri yükleme (ingestion) pipeline'ı |
| `hafta4.py` | Tam chatbot (ana uygulama) |
| `test.py` | 10 soruluk otomatik test paketi |
| `test-sonuclari.md` | Test raporu ve değerlendirme (eşik 0.45) |
| `test-sonuclari-esik-0.50.md` | Karşılaştırma için ilk test raporu (eşik 0.50) |
| `belgeler/` | Bilgi bankası: 6 iktisat konusunda ders notu |

## Test Sonuçları ve Tasarım Kararları

10 soruluk test paketiyle değerlendirildi: **6 doğru, 3 kısmen doğru, 1 bilinen
sınırlılık.** Öne çıkan bulgular:

- **Model seçimi:** qwen2.5-0.5b Türkçe'de yetersiz kaldı (tekrar, tutarsızlık);
  1.5b kısmen düzeldi; 7b ile kabul edilebilir kaliteye ulaşıldı. Küçük model =
  hız, büyük model = kalite ödünleşimi gözlemlendi.
- **Uydurma önleme:** Benzerlik puanı eşiği (0.45) sayesinde bot, bilgi bankasında
  olmayan konularda (ör. Bitcoin) cevap uydurmak yerine "bilmiyorum" diyor.
- **Eşik optimizasyonu:** 0.50 eşiği geçerli soruları da reddediyordu (false
  negative); testlerle 0.45'e ayarlandı. Ağır yazım hatalı sorular ile konu dışı
  sorular aynı puan aralığına düşebildiği için mükemmel ayrım mümkün değil
  (kesinlik/kapsam ödünleşimi).
- **Sınırlılıklar:** Küçük yerel modeller bağlama %100 sadık kalmıyor; nadiren
  cevaba başka dil karışabiliyor.

Ayrıntılar için `test-sonuclari.md` dosyasına bakınız.

## Kaynaklar

- [Microsoft Learn — Get started with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started)
- [Microsoft Learn — Tutorial: Build a RAG application](https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app)
- [Foundry Local SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
