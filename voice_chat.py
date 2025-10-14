"""
Voice Chat - Hlasový chat s AI agentem
"""
from ai_core import AIAgent
from voice_handler import VoiceHandler
import sys


def voice_chat_loop():
    """
    Hlavní smyčka hlasového chatu
    """
    print("🎤 Hlasový chat s AI agentem")
    print("=" * 50)
    print("\nNapište 'text' pro textový mód")
    print("Napište 'hlas' pro hlasový mód")
    print("Napište 'konec' pro ukončení\n")

    agent = AIAgent()
    voice = VoiceHandler()

    mode = 'text'  # Default mód

    while True:
        try:
            # Přepínání módů
            command = input(f"\n[Mód: {mode}] Příkaz nebo zpráva: ").strip().lower()

            if command in ['konec', 'exit', 'quit']:
                print("👋 Nashledanou!")
                break
            elif command == 'text':
                mode = 'text'
                print("✍️  Přepnuto na textový mód")
                continue
            elif command == 'hlas':
                mode = 'hlas'
                print("🎤 Přepnuto na hlasový mód")
                continue
            elif command == '/reset':
                agent.reset_conversation()
                print("🔄 Konverzace resetována")
                continue
            elif command == '/help':
                print("""
🤖 Nápověda:

Módy:
  text  - Textový chat
  hlas  - Hlasový chat (rozpoznávání + syntéza)

Příkazy:
  /reset - Resetuje konverzaci
  /help  - Zobrazí nápovědu
  konec  - Ukončí program
                """)
                continue

            # Zpracování podle módu
            if mode == 'text':
                if not command:
                    continue
                user_input = command

            else:  # hlasový mód
                print("\n🎤 Poslouchám... (mluvte do mikrofonu)")
                user_input = voice.speech_to_text()

                if not user_input:
                    print("❌ Nerozpoznal jsem žádný text, zkuste znovu")
                    continue

                print(f"✅ Rozpoznáno: {user_input}")

            # Získej odpověď od AI
            print("🤔 Přemýšlím...")
            response = agent.chat(user_input)
            print(f"\n🤖 Agent: {response}")

            # V hlasovém módu přečti odpověď
            if mode == 'hlas':
                print("🔊 Přehrávám odpověď...")
                voice.text_to_speech_and_play(response)

        except KeyboardInterrupt:
            print("\n\n👋 Ukončeno pomocí Ctrl+C")
            break
        except Exception as e:
            print(f"\n❌ Chyba: {e}")
            continue


if __name__ == "__main__":
    try:
        voice_chat_loop()
    except Exception as e:
        print(f"❌ Fatální chyba: {e}")
        sys.exit(1)
