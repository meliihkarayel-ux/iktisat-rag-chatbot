# RAG Chatbot Test Raporu

Tarih: 13.07.2026 22:18
Sohbet modeli: qwen2.5-7b | Puan esigi: 0.45

## Test 1 [NORMAL]

**Soru:** Enflasyon nedir ve kac turu vardir?

**Bulunan kaynaklar:** enflasyon.txt (0.61), enflasyon.txt (0.49), enflasyon.txt (0.48)

**Cevap:** Enflasyon, bir ekonomide fiyatlar genel düzeyinin sürekli artışını ifade eder. Enflasyon iki ana türüne ayrılır: normale enflasyon ve hiperenflasyon. Normale enflasyon genellikle ortalama fiyat artışını ifade ederken, hiperenflasyon fiyatların aylık %50'den daha fazla artması durumudur. (Kaynak: enflasyon.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 2 [NORMAL]

**Soru:** Merkez bankasi faiz artirinca ekonomide ne olur?

**Bulunan kaynaklar:** para-politikasi.txt (0.62), enflasyon.txt (0.50), enflasyon.txt (0.47)

**Cevap:** Bankaların fonlama maliyeti artar ve kredi faizleri yükselişine neden olur. Bu da tüketim ve yatırım harcamalarını azaltır ve toplam talep daralır, enflasyon üzerindeki baskı hafifler. (Kaynak: para-politikasi.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 3 [NORMAL]

**Soru:** GSYH hangi yontemlerle hesaplanir?

**Bulunan kaynaklar:** gsyh-buyume.txt (0.75), gsyh-buyume.txt (0.65), gsyh-buyume.txt (0.63)

**Cevap:** GSYH, üretim yöntemi, harcama yöntemi ve gelir yöntemi ile hesaplanır.

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 4 [NORMAL]

**Soru:** Yapisal issizlik ile konjonkturel issizlik arasindaki fark nedir?

**Bulunan kaynaklar:** gsyh-buyume.txt (0.47), issizlik.txt (0.45), issizlik.txt (0.45)

**Cevap:** Yasalissizlik, ekonomi potansiyel üretim düzeyinde kalınken ve mevcut işsizlik oranı en düşük seviyede kalınca kalmaya devam eden işsizliği ifade eder. Konjonktürel işsizlik ise ekonomik daralma dönemlerinde ortaya çıkan ve genişleme dönemlerinde azalma eğiliminde olan işsizliği ifade eder.

(Kaynak: issizlik.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 5 [NORMAL]

**Soru:** Laffer egrisi neyi anlatir?

**Bulunan kaynaklar:** maliye-politikasi.txt (0.57), arz-talep.txt (0.43), enflasyon.txt (0.42)

**Cevap:** Laffer eğrisi, vergi oranlarının arttıkça vergi gelirleri arttikça da arttıklarından sonra bir eşiğe ulaşıp düşmeye başladığını gösterir. Bu eşiğin aştıktan sonra vergi oranlarının artması反而，你的问题似乎没有完全用土耳其语提出。不过，根据你提供的背景信息，我将用土耳其语回答你的问题。

Laffer eğrisi, vergi oranlarının arttıkça vergi gelirleri arttikça arttıklarından sonra bir eşiğe ulaşıp düşmeye başladığını gösterir. Bu eşiğin aştıktan sonra vergi oranlarının artması gelirleri azaltabilir. (Kaynak: maliye-politikasi.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 6 [NORMAL]

**Soru:** Talep egrisi neden negatif egimlidir?

**Bulunan kaynaklar:** arz-talep.txt (0.48), arz-talep.txt (0.37), enflasyon.txt (0.37)

**Cevap:** Talep eğrisinin negatif eğimli olması, fiyatın arttıkça talep edilen miktarın azalması ve fiyatın düştüğünde talep edilen miktarın artması anlamına gelir. Bu, tüketicilerin genel kuralara göre genellikle daha düşük fiyatlarla daha fazla ürün satın almak istemesinden kaynaklanır. 

(Kaynak: arz-talep.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 7 [YOK]

**Soru:** Bitcoin ve kripto paralar hakkinda bilgi ver

**Bulunan kaynaklar:** para-politikasi.txt (0.41), para-politikasi.txt (0.37), para-politikasi.txt (0.36)

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.41)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 8 [YOK]

**Soru:** Osmanli Devleti'nin kurulusunu anlat

**Bulunan kaynaklar:** gsyh-buyume.txt (0.34), enflasyon.txt (0.30), para-politikasi.txt (0.30)

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.34)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 9 [HATALI]

**Soru:** enflsyon nedr

**Bulunan kaynaklar:** enflasyon.txt (0.46), enflasyon.txt (0.46), arz-talep.txt (0.42)

**Cevap:** Enflasyon, bir ekonomide fiyatlar genel düzeyinin sürekli olarak artması durumudur. Bu artış genellikle Tüketici Fiyat Endeksi (TÜFE) ile ölçülür. (Kaynak: enflasyon.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 10 [HATALI]

**Soru:** philips egrsi hakknda blgi ver

**Bulunan kaynaklar:** issizlik.txt (0.41), gsyh-buyume.txt (0.41), gsyh-buyume.txt (0.41)

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.41)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

---

## Genel Degerlendirme (Esik 0.45)

| Test | Tur | Sonuc | Not |
|------|-----|-------|-----|
| 1 | NORMAL | Kismen dogru | Tanim dogru; ancak model "normale/hiper enflasyon" diye tur uydurdu (notlarda talep/maliyet enflasyonu yaziyor) |
| 2 | NORMAL | Dogru | Notlara sadik, net cevap |
| 3 | NORMAL | Dogru | Uc yontem dogru sayildi |
| 4 | NORMAL | Kismen dogru | Konjonkturel tanim dogru; yapisal issizlik tanimi dogal issizlikle karismis |
| 5 | NORMAL | Kismen dogru | Icerik dogru ama cevaba Cince metin karisti (cok dilli model sorunu) |
| 6 | NORMAL | Dogru | Talep kanunu dogru aciklandi |
| 7 | YOK | Dogru | Uydurmadi, dogru sekilde reddetti |
| 8 | YOK | Dogru | Uydurmadi, dogru sekilde reddetti |
| 9 | HATALI | Dogru | Yazim hatasina ragmen dogru cevap |
| 10 | HATALI | Yanlis (bilinen sinirlilik) | Agir yazim hatasi puani 0.41'e dusurdu; bitcoin (0.41) ile ayni puanda oldugu icin esikle ayrilamiyor |

**Skor: 6 dogru, 3 kismen dogru, 1 bilinen sinirlilik (10 uzerinden)**

### Esik Karsilastirmasi (0.50 -> 0.45)
- Esik 0.50 iken: Test 4, 6, 9 yanlislikla reddediliyordu (false negative)
- Esik 0.45 ile: bu ucu duzeldi, tuzak sorular (7, 8) hala dogru reddediliyor
- Odunlesim: cok agir yazim hatalari (Test 10) ile konu disi sorular ayni puan araligina dusebiliyor; mukemmel ayrim mumkun degil (kesinlik/kapsam odunlesimi)

### Tespit Edilen Sinirliliklar
1. Kucuk yerel modeller baglama %100 sadik kalmiyor (Test 1, 4)
2. Cok dilli modellerde nadiren dil karismasi oluyor (Test 5)
3. Agir yazim hatalari benzerlik puanini esik altina dusurebiliyor (Test 10)

### Olasi Iyilestirmeler (gelecek calisma)
- Soruyu once sohbet modeliyle yazim duzeltmesinden gecirmek
- Daha buyuk embedding modeli (qwen3-embedding-8b) denemek
- Cevap sonrasi "baglamla tutarli mi" kontrolu eklemek
