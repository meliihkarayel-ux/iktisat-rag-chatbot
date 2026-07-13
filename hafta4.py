# HAFTA 4 (v3): TAM CHATBOT - Iktisat Ders Asistani
# Yeni: PUAN ESIGI - benzerlik dusukse modele sormadan "bilgi yok" der.
#       Boylece bot konu disi sorularda uydurma yapamaz.
# Calistirmak icin: python hafta4.py

import json
import math
import sqlite3

from foundry_local_sdk import Configuration, FoundryLocalManager

VERITABANI = "bilgi.db"
EMBEDDING_MODELI = "qwen3-embedding-0.6b"
SOHBET_MODELI = "qwen2.5-7b"
KAC_PARAGRAF = 3        # modele verilecek paragraf sayisi
MAKS_KARAKTER = 800     # guvenlik freni: cevap bu uzunlugu asarsa kes
PUAN_ESIGI = 0.45       # en iyi eslesme bunun altindaysa "bilgi yok" de (testle ayarlandi)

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


def ilgili_paragraflari_bul(db, embedding_client, soru, kac_tane=KAC_PARAGRAF):
    soru_vektoru = embedding_client.generate_embedding(soru).data[0].embedding

    sonuclar = []
    for kaynak, metin, vektor_json in db.execute("SELECT kaynak, metin, vektor FROM parcalar"):
        puan = kosinus_benzerligi(soru_vektoru, json.loads(vektor_json))
        sonuclar.append((puan, kaynak, metin))

    sonuclar.sort(reverse=True)
    return sonuclar[:kac_tane]


def main():
    try:
        db = sqlite3.connect(f"file:{VERITABANI}?mode=rw", uri=True)
    except sqlite3.OperationalError:
        print(f"HATA: '{VERITABANI}' bulunamadi. Once 'python hafta3.py' calistir!")
        return

    config = Configuration(app_name="rag_projesi")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    manager.download_and_register_eps()

    print("Modeller yukleniyor...")
    embedding_model = manager.catalog.get_model(EMBEDDING_MODELI)
    embedding_model.download(lambda p: print(f"\rEmbedding modeli: %{p:.1f}", end="", flush=True))
    print()
    embedding_model.load()
    embedding_client = embedding_model.get_embedding_client()

    sohbet_model = manager.catalog.get_model(SOHBET_MODELI)
    sohbet_model.download(lambda p: print(f"\rSohbet modeli: %{p:.1f}", end="", flush=True))
    print()
    sohbet_model.load()
    sohbet_client = sohbet_model.get_chat_client()

    print("\n" + "=" * 55)
    print("  IKTISAT DERS ASISTANI - cevrimdisi, tamamen yerel")
    print("=" * 55)
    print("Konular: enflasyon, arz-talep, para politikasi,")
    print("GSYH-buyume, issizlik, maliye politikasi")
    print("Cikmak icin bos birak ve Enter'a bas.\n")

    while True:
        soru = input("Soru: ").strip()
        if not soru:
            break

        # RETRIEVE: ilgili paragraflari bul
        bulunanlar = ilgili_paragraflari_bul(db, embedding_client, soru)
        en_iyi_puan = bulunanlar[0][0] if bulunanlar else 0.0

        print("  (kullanilan kaynaklar: " +
              ", ".join(f"{kaynak} {puan:.2f}" for puan, kaynak, _ in bulunanlar) + ")")

        # PUAN ESIGI KONTROLU: eslesme zayifsa modele hic sorma!
        if en_iyi_puan < PUAN_ESIGI:
            print("\nCevap: Bu konuda notlarimda bilgi bulamadim. "
                  "(en iyi eslesme puani: %.2f, esik: %.2f)\n" % (en_iyi_puan, PUAN_ESIGI))
            continue

        # AUGMENT: paragraflari baglam metnine donustur
        baglam = "\n\n".join(
            f"[{kaynak}]\n{metin}" for puan, kaynak, metin in bulunanlar
        )

        # GENERATE: modele baglami ver, cevabi yazdir
        mesajlar = [
            {"role": "system", "content": SISTEM_TALIMATI.format(baglam=baglam)},
            {"role": "user", "content": soru},
        ]

        print("\nCevap: ", end="", flush=True)
        yazilan = 0
        for chunk in sohbet_client.complete_streaming_chat(mesajlar):
            if chunk.choices and chunk.choices[0].delta.content:
                parca = chunk.choices[0].delta.content
                print(parca, end="", flush=True)
                yazilan += len(parca)
                if yazilan > MAKS_KARAKTER:
                    print(" [...kesildi]", end="")
                    break
        print("\n")

    db.close()
    embedding_model.unload()
    sohbet_model.unload()
    print("Gorusuruz! Asistan kapatildi.")


if __name__ == "__main__":
    main()
