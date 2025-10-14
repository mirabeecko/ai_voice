# 🤖 AI Agent - Váš osobní komunikační asistent

Prototyp AI agenta, který za vás komunikuje přes WhatsApp a další platformy. Podporuje textovou i hlasovou komunikaci.

## ✨ Funkce

- 💬 **Textový chat** s vlastní personality
- 🎤 **Hlasový chat** (Speech-to-Text + Text-to-Speech)
- 📱 **WhatsApp integrace** přes Twilio
- 🧠 **Paměť konverzace** - agent si pamatuje kontext
- 🔧 **Přizpůsobitelná osobnost** - definujete vlastní styl komunikace

## 📦 Instalace

### 1. Naklonujte nebo přejděte do složky projektu

```bash
cd ~/ai-agent
```

### 2. Nainstalujte závislosti

```bash
pip install -r requirements.txt
```

**Na Termuxu (Android):**
```bash
pkg install python portaudio ffmpeg
pip install -r requirements.txt
```

### 3. Nastavte API klíče

Zkopírujte `.env.example` do `.env` a vyplňte své API klíče:

```bash
cp .env.example .env
nano .env
```

**Potřebné API klíče:**
- **OpenAI API** - https://platform.openai.com/api-keys
- **Twilio** (pro WhatsApp) - https://www.twilio.com/console

## 🚀 Použití

### Textový chat (základní test)

```bash
python ai_core.py
```

### Hlasový chat

```bash
python voice_chat.py
```

**Příkazy v hlasovém chatu:**
- `text` - Přepne na textový mód
- `hlas` - Přepne na hlasový mód
- `/reset` - Vymaže historii konverzace
- `/help` - Zobrazí nápovědu
- `konec` - Ukončí program

### WhatsApp bot

```bash
python whatsapp_bot.py
```

**Nastavení WhatsApp bota:**

1. Vytvořte účet na [Twilio](https://www.twilio.com)
2. Aktivujte WhatsApp sandbox: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
3. Pro veřejný webhook použijte [ngrok](https://ngrok.com):
   ```bash
   ngrok http 5000
   ```
4. Zkopírujte ngrok URL a nastavte webhook v Twilio:
   - URL: `https://your-ngrok-url.ngrok.io/whatsapp`
   - Method: POST

## 📁 Struktura projektu

```
ai-agent/
├── ai_core.py           # Hlavní AI logika
├── voice_handler.py     # Zpracování hlasu (STT/TTS)
├── voice_chat.py        # Hlasový chat interface
├── whatsapp_bot.py      # WhatsApp integrace
├── requirements.txt     # Python závislosti
├── .env.example         # Šablona pro konfiguraci
└── README.md           # Tato dokumentace
```

## 🎨 Přizpůsobení osobnosti

Upravte personality prompt v `ai_core.py`:

```python
agent = AIAgent(personality_prompt="""
Jsi můj osobní asistent s těmito vlastnostmi:
- Mluvíš jako kamarád, neformálně
- Máš smysl pro humor
- Zajímáš se o technologie
- Jsi nápomocný a přátelský
""")
```

## 🔧 Pokročilé funkce

### Klonování hlasu

Pro skutečné klonování vašeho hlasu doporučuji:

1. **ElevenLabs API** (nejjednodušší)
   - https://elevenlabs.io
   - Nahrát 1-5 minut svého hlasu
   - Získat API klíč a voice ID

2. **Coqui TTS** (open-source)
   - https://github.com/coqui-ai/TTS
   - Natrénovat vlastní model (vyžaduje více dat)

3. **PlayHT**
   - https://play.ht
   - Profesionální klonování hlasu

### Integrace s dalšími platformami

**Facebook/Instagram:**
- Použijte Facebook Graph API
- Vyžaduje Business účet a schválení aplikace

**TikTok:**
- Omezená API funkcionalita
- Zatím není plně podporováno automatizace

## ⚠️ Důležité upozornění

1. **Právní odpovědnost:** Vždy informujte lidi, že komunikují s AI
2. **Privacy:** Neukládejte citlivé informace bez souhlasu
3. **ToS:** Plná automatizace může porušovat podmínky služeb sociálních sítí
4. **GDPR:** Dodržujte pravidla ochrany osobních údajů

## 🐛 Řešení problémů

### Chyba s PyAudio (mikrofon)

**Linux/Termux:**
```bash
pkg install portaudio
pip install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

### Chyba s OpenAI API

Zkontrolujte:
- Máte správný API klíč v `.env`
- Máte kredit na OpenAI účtu
- API klíč má správná oprávnění

### WhatsApp webhook nefunguje

- Ujistěte se, že ngrok běží
- Zkontrolujte URL v Twilio konzoli
- Ověřte, že Flask server běží

## 📚 Další kroky

1. **Vylepšení personality** - Natrénujte model na vašich zprávách
2. **Hlasové klonování** - Implementujte ElevenLabs nebo Coqui
3. **Multi-platforma** - Přidejte Facebook, Instagram, Telegram
4. **Databáze** - Použijte Redis/PostgreSQL pro perzistenci
5. **Analytics** - Sledujte metriky konverzací

## 💡 Nápady na rozšíření

- 🎯 Auto-reply na základě pravidel
- 📊 Dashboard pro správu konverzací
- 🔔 Notifikace při důležitých zprávách
- 🌍 Překládání do různých jazyků
- 🤝 Integration s CRM systémy

## 📞 Podpora

Máte otázky nebo problémy? Kontaktujte vývojáře nebo otevřete issue na GitHubu.

## 📄 Licence

MIT License - Použijte jak chcete, na vlastní riziko.

---

**Varování:** Tento prototyp je pro výukové a testovací účely. Pro produkční použití implementujte proper security, error handling, a rate limiting.
