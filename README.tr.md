<p align="right"><a href="README.md">English</a> · <b>Türkçe</b></p>

# Raspberry AI Voice Assistant

Raspberry Pi 4 üzerinde çalışan bir sesli asistan. Adını söyleyip sorunu soruyorsun, ChatGPT ile bulduğu cevabı sesli okuyor.

**Proje tarihi:** 16.05.2024 (GitHub'da yayın: Aralık 2026)<br>
**Geliştiren:** Görkem Ergen

> [!IMPORTANT]
> Bu repoda API anahtarı yoktur. Çalıştırmak için **kendi kişisel OpenAI API anahtarını** eklemen gerekir. Bkz. [API anahtarını ekle](#api-anahtarını-ekle).

## Nasıl çalışıyor

```mermaid
flowchart LR
    A[USB mikrofon] --> B[Sesi yazıya çevirme<br>Google]
    B --> C{Uyandırma kelimesi<br>duyuldu mu?}
    C -- hayır --> A
    C -- evet --> D[ChatGPT]
    D --> E[Yazıyı sese çevirme<br>eSpeak]
    E --> F[Bluetooth hoparlör]
```

1. Asistan mikrofonu dinler ve konuşmayı yazıya çevirir.
2. Cümlede uyandırma kelimesi (varsayılan `Rocky`) geçiyorsa ondan sonraki kısım ChatGPT'ye gönderilir.
3. Cevap sesli okunur. Son beş soru ve cevap hatırlandığı için devam soruları sorulabilir.

## Donanım

- Raspberry Pi 4 Model B
- 32 GB SD kart
- USB mikrofon
- Bluetooth hoparlör
- USB-C güç adaptörü

## Kurulum

Raspberry Pi OS (Bullseye veya Bookworm) ve internet bağlantısı gerekir.

```bash
sudo apt update
sudo apt install git python3-venv python3-dev portaudio19-dev espeak flac

git clone https://github.com/gorkem07e/raspberry-ai-voice-assistant.git
cd raspberry-ai-voice-assistant

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Mikrofonu ve hoparlörü bağla, sonra ses ayarlarından varsayılan giriş ve çıkış olarak seç.

## API anahtarını ekle

1. [OpenAI API anahtarları sayfasından](https://platform.openai.com/api-keys) bir anahtar oluştur. API kullanımı kendi OpenAI hesabından ücretlendirilir.
2. Kendi ayar dosyanı oluştur:

   ```bash
   cp .env.example .env
   nano .env
   ```

3. `your-openai-api-key` yazan yere kendi anahtarını yaz:

   ```ini
   OPENAI_API_KEY=your-openai-api-key
   ```

`.env` dosyası `.gitignore` içinde olduğu için git onu commit'lerine almaz. Anahtarını kodun içine yazma ve kimseyle paylaşma.

## Kullanım

```bash
python assistant.py
```

Ortam gürültüsünü ölçerken bir saniye sessiz kal, sonra konuş:

| Söylediğin | Ne olur |
| --- | --- |
| "Rocky, what is the capital of France?" | Soruyu cevaplar |
| "Rocky" | "Yes?" der; adını sorunla birlikte tekrar söyle |
| "Rocky, goodbye" | Asistanı kapatır |

`Ctrl+C` ile de durdurabilirsin.

## Ayarlar

Bu değerleri `assistant.py` dosyasının başından değiştirebilirsin:

| Ayar | Varsayılan | Anlamı |
| --- | --- | --- |
| `MODEL` | `gpt-3.5-turbo` | ChatGPT modeli |
| `WAKE_WORD` | `rocky` | Asistanın cevap verdiği isim, küçük harfle |
| `LANGUAGE` | `en-US` | Konuştuğun dil, örneğin `tr-TR` |
| `SPEECH_RATE` | `130` | Dakikadaki kelime sayısı olarak okuma hızı |

## Bilmende fayda var

- Konuşmayı Google'ın çevrimiçi servisi yazıya çevirir. Yani asistan açıkken sadece uyandırma kelimesi geçen cümleler değil, mikrofonun duyduğu her şey oraya gönderilir.
- Proje kendi döneminin kütüphane sürümlerini kullanır (`openai 0.28`). `openai` kütüphanesinin yeni sürümleri bu kodla çalışmaz.
- OpenAI varsayılan modeli artık sunmuyorsa `MODEL` değerine başka bir sohbet modeli yaz.
- Terminalde çıkan `ALSA` ve `jack server` satırları Raspberry Pi'de sık görülür, genelde önemsizdir.

## Dosyalar

| Dosya | Görevi |
| --- | --- |
| `assistant.py` | Asistanın kendisi |
| `requirements.txt` | Python kütüphaneleri |
| `.env.example` | API anahtarı için şablon |
