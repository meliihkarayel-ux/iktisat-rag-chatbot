# HAFTA 3: VERI YUKLEME (INGESTION) + ARAMA
# Calistirmak icin: python hafta3.py
#
# Bu program:
#   1) 'belgeler' klasorundeki tum .txt dosyalarini okur
#   2) Her dosyayi paragraflara boler (chunk'lama)
#   3) Her parcayi vektore cevirir (embedding)
#   4) Hepsini 'bilgi.db' veritabanina kaydeder
#   5) Sonra soru sorup en ilgili parcalari bulmani saglar
#
# ONEMLI: Once 'belgeler' klasoru olustur ve icine .txt dosyalari koy!

import json
import math
import sqlite3
from pathlib import Path

from foundry_local_sdk import Configuration, FoundryLocalManager

BELGE_KLASORU = "belgeler"   # .txt dosyalarinin oldugu klasor
VERITABANI = "bilgi.db"      # olusturulacak veritabani dosyasi


def kosinus_benzerligi(a, b):
    """1'e yakin puan = anlamca cok benzer."""
    carpim = sum(x * y for x, y in zip(a, b))
    uzunluk_a = math.sqrt(sum(x * x for x in a))
    uzunluk_b = math.sqrt(sum(x * x for x in b))
    return carpim / (uzunluk_a * uzunluk_b) if uzunluk_a and uzunluk_b else 0.0


def belgeleri_oku_ve_parcala():
    """belgeler klasorundeki .txt dosyalarini okur, paragraflara boler.
    Geriye (dosya_adi, paragraf_metni) ciftlerinin listesini dondurur."""
    klasor = Path(BELGE_KLASORU)
    if not klasor.exists():
        print(f"HATA: '{BELGE_KLASORU}' klasoru bulunamadi!")
        print("Once bu klasoru olusturup icine .txt dosyalari koymalisin.")
        return []

    parcalar = []
    for dosya in sorted(klasor.glob("*.txt")):
        metin = dosya.read_text(encoding="utf-8")
        # Bos satirlardan bolerek paragraflara ayir
        for paragraf in metin.split("\n\n"):
            paragraf = paragraf.strip()
            # Cok kisa parcalari (bosluk, tek kelime) atla
            if len(paragraf) > 40:
                parcalar.append((dosya.name, paragraf))
    return parcalar


def main():
    # ---- 1) Belgeleri oku ve parcala ----
    parcalar = belgeleri_oku_ve_parcala()
    if not parcalar:
        return
    print(f"{len(parcalar)} paragraf bulundu. Ornek ilk parca:")
    print(f"  [{parcalar[0][0]}] {parcalar[0][1][:80]}...\n")

    # ---- 2) Embedding modelini yukle ----
    config = Configuration(app_name="rag_projesi")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    manager.download_and_register_eps()

    model = manager.catalog.get_model("qwen3-embedding-0.6b")
    model.download(lambda p: print(f"\rModel indiriliyor: %{p:.1f}", end="", flush=True))
    print()
    model.load()
    client = model.get_embedding_client()
    print("Embedding modeli hazir.\n")

    # ---- 3) Tum parcalari vektore cevir ----
    print("Paragraflar vektore cevriliyor (parca sayisina gore surebilir)...")
    metinler = [p[1] for p in parcalar]
    cevap = client.generate_embeddings(metinler)
    vektorler = [item.embedding for item in cevap.data]
    print(f"{len(vektorler)} paragraf vektore cevrildi.\n")

    # ---- 4) Veritabanina kaydet ----
    db = sqlite3.connect(VERITABANI)
    db.execute("DROP TABLE IF EXISTS parcalar")
    db.execute("""CREATE TABLE parcalar (
        id INTEGER PRIMARY KEY,
        kaynak TEXT,   -- hangi dosyadan geldigi (sunumda 'kaynak gosterme' icin)
        metin TEXT,
        vektor TEXT
    )""")
    for (kaynak, metin), vektor in zip(parcalar, vektorler):
        db.execute("INSERT INTO parcalar (kaynak, metin, vektor) VALUES (?, ?, ?)",
                   (kaynak, metin, json.dumps(vektor)))
    db.commit()
    print(f"Hepsi '{VERITABANI}' dosyasina kaydedildi.\n")

    # ---- 5) Arama testi ----
    print("Simdi notlarinla ilgili bir soru sor (cikmak icin bos Enter):\n")
    while True:
        soru = input("Soru: ").strip()
        if not soru:
            break

        soru_vektoru = client.generate_embedding(soru).data[0].embedding

        sonuclar = []
        for kaynak, metin, vektor_json in db.execute("SELECT kaynak, metin, vektor FROM parcalar"):
            puan = kosinus_benzerligi(soru_vektoru, json.loads(vektor_json))
            sonuclar.append((puan, kaynak, metin))

        sonuclar.sort(reverse=True)
        print("\nEn ilgili 3 paragraf:")
        for puan, kaynak, metin in sonuclar[:3]:
            print(f"\n  [{puan:.3f}] ({kaynak})")
            print(f"  {metin[:200]}{'...' if len(metin) > 200 else ''}")
        print()

    db.close()
    model.unload()
    print("Bitti! Veritabanin hazir — gelecek hafta buna chatbot'u baglayacagiz.")


if __name__ == "__main__":
    main()
