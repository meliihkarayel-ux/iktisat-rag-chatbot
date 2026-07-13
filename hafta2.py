# HAFTA 2 ALISTIRMASI: Embedding + Benzerlik Aramasi + SQLite
# Calistirmak icin: python hafta2.py
#
# Bu program 3 seyi ogretir:
#   1) EMBEDDING: Metni sayilara (vektore) cevirme
#   2) SQLITE: Bu vektorleri bir veritabani dosyasina kaydetme
#   3) BENZERLIK ARAMASI: Sordugun soruya anlamca en yakin cumleyi bulma
#
# Dikkat: Burada henuz chatbot yok! Sadece "arama" kismini ogreniyoruz.
# Gelecek hafta bu aramayi yapay zeka modeliyle birlestirecegiz.

import json      # vektoru metne cevirip veritabanina yazmak icin
import math      # karekok hesabi icin
import sqlite3   # Python'un icinde hazir gelen mini veritabani

from foundry_local_sdk import Configuration, FoundryLocalManager

# ---------------------------------------------------------------
# BILGI BANKASI: Botumuzun "bildigi" cumleler.
# Ileride bunlarin yerine kendi belgelerin gelecek.
# ---------------------------------------------------------------
belgeler = [
    "Kedi evcil bir hayvandir ve fare yakalamayi sever.",
    "Futbol dunyada en cok izlenen spordur.",
    "Python, yeni baslayanlar icin ideal bir programlama dilidir.",
    "Istanbul, Turkiye'nin en kalabalik sehridir.",
    "Elma ve muz saglikli meyvelerdir.",
    "Yapay zeka modelleri buyuk miktarda veriyle egitilir.",
]


def kosinus_benzerligi(a, b):
    """Iki vektorun ne kadar 'ayni yonu gosterdigini' olcer.
    Sonuc 1'e ne kadar yakinsa, iki metin anlamca o kadar benzerdir."""
    carpim = sum(x * y for x, y in zip(a, b))
    uzunluk_a = math.sqrt(sum(x * x for x in a))
    uzunluk_b = math.sqrt(sum(x * x for x in b))
    return carpim / (uzunluk_a * uzunluk_b) if uzunluk_a and uzunluk_b else 0.0


def main():
    # ---- 1) Foundry Local'i baslat ve embedding modelini yukle ----
    config = Configuration(app_name="rag_projesi")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    manager.download_and_register_eps()

    model = manager.catalog.get_model("qwen3-embedding-0.6b")
    model.download(lambda p: print(f"\rEmbedding modeli indiriliyor: %{p:.1f}", end="", flush=True))
    print()
    model.load()
    client = model.get_embedding_client()
    print("Embedding modeli hazir.\n")

    # ---- 2) Tum cumleleri vektore cevir ----
    cevap = client.generate_embeddings(belgeler)
    vektorler = [item.embedding for item in cevap.data]
    print(f"{len(belgeler)} cumle vektore cevrildi.")
    print(f"Ornek: ilk cumlenin vektoru {len(vektorler[0])} sayidan olusuyor.")
    print(f"Ilk 5 sayisi: {vektorler[0][:5]}\n")

    # ---- 3) SQLite veritabanina kaydet ----
    # Bu satir klasorunde 'bilgi.db' adinda bir dosya olusturur.
    db = sqlite3.connect("bilgi.db")
    db.execute("DROP TABLE IF EXISTS belgeler")  # eski tabloyu sil (temiz baslangic)
    db.execute("CREATE TABLE belgeler (id INTEGER PRIMARY KEY, metin TEXT, vektor TEXT)")
    for metin, vektor in zip(belgeler, vektorler):
        # Vektor bir sayi listesi; JSON metnine cevirip kaydediyoruz
        db.execute("INSERT INTO belgeler (metin, vektor) VALUES (?, ?)",
                   (metin, json.dumps(vektor)))
    db.commit()
    print("Cumleler ve vektorleri 'bilgi.db' dosyasina kaydedildi.\n")

    # ---- 4) Arama dongusu: soru sor, en benzer cumleyi bul ----
    print("Simdi bir soru yaz (ornek: 'evcil hayvanlar hakkinda ne biliyorsun?')")
    print("Cikmak icin bos birak ve Enter'a bas.\n")

    while True:
        soru = input("Soru: ").strip()
        if not soru:
            break

        # Soruyu da vektore cevir
        soru_cevap = client.generate_embedding(soru)
        soru_vektoru = soru_cevap.data[0].embedding

        # Veritabanindaki TUM kayitlari oku ve benzerlik puani hesapla
        sonuclar = []
        for satir in db.execute("SELECT metin, vektor FROM belgeler"):
            metin, vektor_json = satir
            vektor = json.loads(vektor_json)  # JSON metnini tekrar sayi listesine cevir
            puan = kosinus_benzerligi(soru_vektoru, vektor)
            sonuclar.append((puan, metin))

        # Puana gore sirala, en iyi 3'u goster
        sonuclar.sort(reverse=True)
        print("\nEn benzer cumleler:")
        for puan, metin in sonuclar[:3]:
            print(f"  [{puan:.3f}]  {metin}")
        print()

    # ---- 5) Temizlik ----
    db.close()
    model.unload()
    print("Bitti! bilgi.db dosyasi klasorunde duruyor, silinmedi.")


if __name__ == "__main__":
    main()
