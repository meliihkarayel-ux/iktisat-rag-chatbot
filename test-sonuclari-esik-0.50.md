# RAG Chatbot Test Raporu

Tarih: 13.07.2026 22:08
Sohbet modeli: qwen2.5-7b | Puan esigi: 0.5

## Test 1 [NORMAL]

**Soru:** Enflasyon nedir ve kac turu vardir?

**Bulunan kaynaklar:** enflasyon.txt (0.61), enflasyon.txt (0.49), enflasyon.txt (0.48)

**Cevap:** Enflasyon, bir ekonomide fiyatlar genel düzeyinin sürekli olarak artması durumudur. Enflasyon genellikle iki tür olarak sınıflandırılır: normale enflasyon ve hiperenflasyon. Normale enflasyon, fiyat artışlarının temel olarak kontrol altında kalırken, hiperenflasyon ise fiyatların aylık yüzde 50'nin üzerinde arttığı aşırı enflasyon durumudur.

(Kaynak: enflasyon.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 2 [NORMAL]

**Soru:** Merkez bankasi faiz artirinca ekonomide ne olur?

**Bulunan kaynaklar:** para-politikasi.txt (0.62), enflasyon.txt (0.50), enflasyon.txt (0.47)

**Cevap:** Bankaların fonlama maliyeti artar ve kredi faizleri yükseliş gösterir. Bu da tüketim ve yatırım harcamalarını azaltır ve toplam talep daralır, böylece enflasyon üzerindeki baskı hafifler. (Kaynak: para-politikasi.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 3 [NORMAL]

**Soru:** GSYH hangi yontemlerle hesaplanir?

**Bulunan kaynaklar:** gsyh-buyume.txt (0.75), gsyh-buyume.txt (0.65), gsyh-buyume.txt (0.63)

**Cevap:** GSYH üç yöntemle hesaplanır: Üretim yöntemi, harcama yöntemi ve gelir yöntemi. Bu yöntemlerdeki hesaplamaların birbirleriyle uyumlu olması önemlidir. (Kaynak: gsyh-buyume.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 4 [NORMAL]

**Soru:** Yapisal issizlik ile konjonkturel issizlik arasindaki fark nedir?

**Bulunan kaynaklar:** gsyh-buyume.txt (0.47), issizlik.txt (0.45), issizlik.txt (0.45)

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.47)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 5 [NORMAL]

**Soru:** Laffer egrisi neyi anlatir?

**Bulunan kaynaklar:** maliye-politikasi.txt (0.57), arz-talep.txt (0.43), enflasyon.txt (0.42)

**Cevap:** Laffer eğrisi, vergi oranları ile vergi gelirleri arasındaki ilişkiyi gösterir. Vergi oranlarının belirli bir eşiği aştığında, çalışma ve yatırım teşvikleri zayıflayarak vergi gelirleri düşebileceğini vurgular. (Kaynak: maliye-politikasi.txt)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 6 [NORMAL]

**Soru:** Talep egrisi neden negatif egimlidir?

**Bulunan kaynaklar:** arz-talep.txt (0.48), arz-talep.txt (0.37), enflasyon.txt (0.37)

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.48)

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

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.46)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_

## Test 10 [HATALI]

**Soru:** philips egrsi hakknda blgi ver

**Bulunan kaynaklar:** issizlik.txt (0.41), gsyh-buyume.txt (0.41), gsyh-buyume.txt (0.41)

**Cevap:** Bu konuda notlarimda bilgi bulamadim. (en iyi puan: 0.41)

**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_
