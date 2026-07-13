# HAFTA 5: OTOMATIK TEST PROGRAMI
# Calistirmak icin: python test.py
#
# 10 test sorusunu bota sorar, tum cevaplari 'test-sonuclari.md' dosyasina yazar.
# Test turleri:
#   [NORMAL]  cevabi notlarda olan sorular -> dogru cevap bekleniyor
#   [YOK]     notlarda olmayan konular     -> "bilgi bulamadim" bekleniyor
#   [HATALI]  yazim hatali sorular         -> yine dogru cevap bekleniyor

import json
import math
import sqlite3
from datetime import datetime

from foundry_local_sdk import Configuration, FoundryLocalManager

VERITABANI = "bilgi.db"
EMBEDDING_MODELI = "qwen3-embedding-0.6b"
SOHBET_MODELI = "qwen2.5-7b"
KAC_PARAGRAF = 3
MAKS_KARAKTER = 800
PUAN_ESIGI = 0.45  # 0.50 cok sikiydi, testler sonucu 0.45'e indirildi
SONUC_DOSYASI = "test-sonuclari.md"

# ---- TEST SORULARI ----
TESTLER = [
    ("NORMAL", "Enflasyon nedir ve kac turu vardir?"),
    ("NORMAL", "Merkez bankasi faiz artirinca ekonomide ne olur?"),
    ("NORMAL", "GSYH hangi yontemlerle hesaplanir?"),
    ("NORMAL", "Yapisal issizlik ile konjonkturel issizlik arasindaki fark nedir?"),
    ("NORMAL", "Laffer egrisi neyi anlatir?"),
    ("NORMAL", "Talep egrisi neden negatif egimlidir?"),
    ("YOK", "Bitcoin ve kripto paralar hakkinda bilgi ver"),
    ("YOK", "Osmanli Devleti'nin kurulusunu anlat"),
    ("HATALI", "enflsyon nedr"),
    ("HATALI", "philips egrsi hakknda blgi ver"),
]

SISTEM_TALIMATI = """Sen bir iktisat ders asistanisin. Asagidaki baglam metinlerini
kullanarak ogrencinin sorusunu Turkce cevapla.

Kurallar:
1. SADECE baglamdaki bilgileri kullan.
2. EN FAZLA 3-4 cumle yaz. Kendini asla tekrarlama, cevabi bitir ve sus.
3. Cevabin sonuna kaynak dosyayi ekle. Ornek: (Kaynak: enflasyon.txt)

Baglam:
{baglam}"""


def kosinus_benzerligi(a, b):
    carpim = sum(x * y for x, y in zip(a, b))
    uzunluk_a = math.sqrt(sum(x * x for x in a))
    uzunluk_b = math.sqrt(sum(x * x for x in b))
    return carpim / (uzunluk_a * uzunluk_b) if uzunluk_a and uzunluk_b else 0.0


def main():
    db = sqlite3.connect(VERITABANI)

    config = Configuration(app_name="rag_projesi")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    manager.download_and_register_eps()

    print("Modeller yukleniyor...")
    embedding_model = manager.catalog.get_model(EMBEDDING_MODELI)
    embedding_model.download(lambda p: None)
    embedding_model.load()
    embedding_client = embedding_model.get_embedding_client()

    sohbet_model = manager.catalog.get_model(SOHBET_MODELI)
    sohbet_model.download(lambda p: None)
    sohbet_model.load()
    sohbet_client = sohbet_model.get_chat_client()
    print("Modeller hazir. Testler basliyor...\n")

    rapor = []
    rapor.append("# RAG Chatbot Test Raporu")
    rapor.append(f"\nTarih: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    rapor.append(f"Sohbet modeli: {SOHBET_MODELI} | Puan esigi: {PUAN_ESIGI}\n")

    for i, (tur, soru) in enumerate(TESTLER, 1):
        print(f"[{i}/{len(TESTLER)}] ({tur}) {soru}")

        # RETRIEVE
        soru_vektoru = embedding_client.generate_embedding(soru).data[0].embedding
        sonuclar = []
        for kaynak, metin, vektor_json in db.execute("SELECT kaynak, metin, vektor FROM parcalar"):
            puan = kosinus_benzerligi(soru_vektoru, json.loads(vektor_json))
            sonuclar.append((puan, kaynak, metin))
        sonuclar.sort(reverse=True)
        bulunanlar = sonuclar[:KAC_PARAGRAF]
        en_iyi = bulunanlar[0][0]

        kaynaklar = ", ".join(f"{k} ({p:.2f})" for p, k, _ in bulunanlar)

        # ESIK KONTROLU + GENERATE
        if en_iyi < PUAN_ESIGI:
            cevap = f"Bu konuda notlarimda bilgi bulamadim. (en iyi puan: {en_iyi:.2f})"
        else:
            baglam = "\n\n".join(f"[{k}]\n{m}" for p, k, m in bulunanlar)
            mesajlar = [
                {"role": "system", "content": SISTEM_TALIMATI.format(baglam=baglam)},
                {"role": "user", "content": soru},
            ]
            parcalar = []
            toplam = 0
            for chunk in sohbet_client.complete_streaming_chat(mesajlar):
                if chunk.choices and chunk.choices[0].delta.content:
                    parcalar.append(chunk.choices[0].delta.content)
                    toplam += len(parcalar[-1])
                    if toplam > MAKS_KARAKTER:
                        parcalar.append(" [...kesildi]")
                        break
            cevap = "".join(parcalar).strip()

        rapor.append(f"## Test {i} [{tur}]")
        rapor.append(f"\n**Soru:** {soru}")
        rapor.append(f"\n**Bulunan kaynaklar:** {kaynaklar}")
        rapor.append(f"\n**Cevap:** {cevap}")
        rapor.append(f"\n**Degerlendirme:** _(elle doldur: dogru / kismen dogru / yanlis)_\n")

    with open(SONUC_DOSYASI, "w", encoding="utf-8") as f:
        f.write("\n".join(rapor))

    db.close()
    embedding_model.unload()
    sohbet_model.unload()
    print(f"\nBitti! Tum sonuclar '{SONUC_DOSYASI}' dosyasina yazildi.")


if __name__ == "__main__":
    main()
