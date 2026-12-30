<p align="right"><b>English</b> · <a href="README.tr.md">Türkçe</a></p>

# Raspberry AI Voice Assistant

A voice assistant that runs on a Raspberry Pi 4. Say its name, ask a question, and it answers out loud using ChatGPT.

**Project date:** 16 May 2024 (published on GitHub in December 2026)<br>
**Developer:** Görkem Ergen

> [!IMPORTANT]
> This repository does not contain an API key. You need **your own personal OpenAI API key** to run it. See [Add your API key](#add-your-api-key).

## How it works

```mermaid
flowchart LR
    A[USB microphone] --> B[Speech to text<br>Google]
    B --> C{Wake word<br>heard?}
    C -- no --> A
    C -- yes --> D[ChatGPT]
    D --> E[Text to speech<br>eSpeak]
    E --> F[Bluetooth speaker]
```

1. The assistant listens to the microphone and turns speech into text.
2. If the sentence contains the wake word (`Rocky` by default), the words after it are sent to ChatGPT.
3. The answer is read out loud. The last five questions and answers are remembered, so follow-up questions work.

## Hardware

- Raspberry Pi 4 Model B
- 32 GB SD card
- USB microphone
- Bluetooth speaker
- USB-C power supply

## Installation

You need Raspberry Pi OS (Bullseye or Bookworm) and an internet connection.

```bash
sudo apt update
sudo apt install git python3-venv python3-dev portaudio19-dev espeak flac

git clone https://github.com/gorkem07e/raspberry-ai-voice-assistant.git
cd raspberry-ai-voice-assistant

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Connect the microphone and the speaker, then choose them as the default input and output in the sound settings.

## Add your API key

1. Create a key on the [OpenAI API keys page](https://platform.openai.com/api-keys). API usage is billed to your own OpenAI account.
2. Make your own settings file:

   ```bash
   cp .env.example .env
   nano .env
   ```

3. Replace `your-openai-api-key` with your key:

   ```ini
   OPENAI_API_KEY=your-openai-api-key
   ```

`.env` is listed in `.gitignore`, so git leaves it out of your commits. Do not write your key into the code or share it with anyone.

## Usage

```bash
python assistant.py
```

Stay quiet for a second while it measures the background noise, then speak:

| You say | What happens |
| --- | --- |
| "Rocky, what is the capital of France?" | Answers the question |
| "Rocky" | Replies "Yes?"; say the name again with your question |
| "Rocky, goodbye" | Closes the assistant |

You can also stop it with `Ctrl+C`.

## Settings

You can change these values at the top of `assistant.py`:

| Setting | Default | Meaning |
| --- | --- | --- |
| `MODEL` | `gpt-3.5-turbo` | ChatGPT model |
| `WAKE_WORD` | `rocky` | Name the assistant responds to, in lowercase |
| `LANGUAGE` | `en-US` | Language you speak, for example `tr-TR` |
| `SPEECH_RATE` | `130` | Speaking speed in words per minute |

## Good to know

- Speech is recognised by Google's online service, so everything said near the microphone while the assistant is running is sent there, not only sentences with the wake word.
- The project uses library versions from its own time (`openai 0.28`). Newer versions of the `openai` library do not work with this code.
- If OpenAI no longer offers the default model, write another chat model in `MODEL`.
- `ALSA` and `jack server` lines in the terminal are common on the Raspberry Pi and can usually be ignored.

## Files

| File | Purpose |
| --- | --- |
| `assistant.py` | The assistant |
| `requirements.txt` | Python libraries |
| `.env.example` | Template for your API key |
