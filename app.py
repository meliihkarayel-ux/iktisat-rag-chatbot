# Foundry Local test - "Hello Model"
# Calistirmak icin terminale: python app.py
# Kaynak: https://learn.microsoft.com/en-us/azure/foundry-local/get-started

from foundry_local_sdk import Configuration, FoundryLocalManager


def main():
    # 1) Foundry Local'i baslat
    config = Configuration(app_name="rag_projesi")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    # 2) Donanim hizlandirma paketlerini indir (sadece ilk seferde uzun surer)
    print("Hazirlik yapiliyor (ilk seferde biraz surebilir)...")
    manager.download_and_register_eps()

    # 3) Kucuk bir modeli sec ve indir (ilk seferde model iner, ~yarim GB)
    model = manager.catalog.get_model("qwen2.5-0.5b")
    model.download(lambda p: print(f"\rModel indiriliyor: %{p:.1f}", end="", flush=True))
    print()

    # 4) Modeli bellege yukle
    model.load()
    print("Model hazir! Soru soruluyor...\n")

    # 5) Modele bir soru sor ve cevabi kelime kelime ekrana yaz
    client = model.get_chat_client()
    messages = [{"role": "user", "content": "What is the golden ratio?"}]

    print("Cevap: ", end="", flush=True)
    for chunk in client.complete_streaming_chat(messages):
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()

    # 6) Isimiz bitti, modeli bellekten cikar
    model.unload()
    print("\nTest basarili! Foundry Local calisiyor.")


if __name__ == "__main__":
    main()
