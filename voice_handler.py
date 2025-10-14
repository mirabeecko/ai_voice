"""
Voice Handler - Zpracování hlasu (Speech-to-Text a Text-to-Speech)
"""
import os
from gtts import gTTS
import speech_recognition as sr
from pydub import AudioSegment
from pydub.playback import play
import tempfile
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class VoiceHandler:
    def __init__(self, language: str = 'cs'):
        """
        Inicializace voice handleru

        Args:
            language: Jazyk pro rozpoznávání a generování řeči (default: cs)
        """
        self.language = language
        self.recognizer = sr.Recognizer()

    def speech_to_text(self, audio_file_path: str = None) -> Optional[str]:
        """
        Převede řeč na text (Speech-to-Text)

        Args:
            audio_file_path: Cesta k audio souboru (pokud None, použije mikrofon)

        Returns:
            Rozpoznaný text nebo None při chybě
        """
        try:
            if audio_file_path:
                # Načti z audio souboru
                with sr.AudioFile(audio_file_path) as source:
                    audio = self.recognizer.record(source)
            else:
                # Načti z mikrofonu
                with sr.Microphone() as source:
                    print("🎤 Poslouchám...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=5)
                    print("✅ Nahrávání dokončeno")

            # Rozpoznej text
            text = self.recognizer.recognize_google(audio, language=self.language)
            return text

        except sr.UnknownValueError:
            print("❌ Nerozuměl jsem, zkus to znovu")
            return None
        except sr.RequestError as e:
            print(f"❌ Chyba při požadavku na Google: {e}")
            return None
        except Exception as e:
            print(f"❌ Neočekávaná chyba: {e}")
            return None

    def text_to_speech(self, text: str, output_file: str = None, slow: bool = False) -> str:
        """
        Převede text na řeč (Text-to-Speech)

        Args:
            text: Text k převedení
            output_file: Cesta k výstupnímu souboru (pokud None, vytvoří dočasný)
            slow: Zpomalená řeč (default: False)

        Returns:
            Cesta k vygenerovanému audio souboru
        """
        try:
            # Vytvoř TTS
            tts = gTTS(text=text, lang=self.language, slow=slow)

            # Urči výstupní soubor
            if output_file is None:
                output_file = tempfile.mktemp(suffix='.mp3')

            # Ulož do souboru
            tts.save(output_file)
            print(f"🔊 Audio uloženo do: {output_file}")

            return output_file

        except Exception as e:
            print(f"❌ Chyba při generování řeči: {e}")
            return None

    def play_audio(self, audio_file_path: str):
        """
        Přehraje audio soubor

        Args:
            audio_file_path: Cesta k audio souboru
        """
        try:
            audio = AudioSegment.from_file(audio_file_path)
            play(audio)
        except Exception as e:
            print(f"❌ Chyba při přehrávání: {e}")

    def text_to_speech_and_play(self, text: str):
        """
        Převede text na řeč a rovnou přehraje

        Args:
            text: Text k převedení a přehrání
        """
        audio_file = self.text_to_speech(text)
        if audio_file:
            self.play_audio(audio_file)
            # Smaž dočasný soubor
            try:
                os.remove(audio_file)
            except:
                pass


class VoiceCloner:
    """
    Placeholder pro pokročilé klonování hlasu
    Pro produkční použití: ElevenLabs API, Coqui TTS, nebo jiné
    """

    def __init__(self, voice_samples_dir: str = None):
        """
        Args:
            voice_samples_dir: Složka s nahrávkami vašeho hlasu pro trénink
        """
        self.voice_samples_dir = voice_samples_dir
        print("⚠️  VoiceCloner je placeholder - pro skutečné klonování hlasu použijte:")
        print("   - ElevenLabs API (https://elevenlabs.io)")
        print("   - Coqui TTS (https://github.com/coqui-ai/TTS)")
        print("   - PlayHT (https://play.ht)")

    def clone_voice(self, text: str) -> str:
        """
        Vygeneruje řeč s vaším hlasem (placeholder)

        Pro implementaci:
        1. Nahrajte 10-30 minut svého hlasu
        2. Natrénujte model nebo použijte API
        3. Implementujte zde generování
        """
        print("⚠️  Klonování hlasu zatím není implementováno")
        print("   Používám standardní TTS místo toho")

        # Fallback na standardní TTS
        handler = VoiceHandler()
        return handler.text_to_speech(text)


if __name__ == "__main__":
    # Testování
    print("🎤 Voice Handler Test\n")

    handler = VoiceHandler()

    print("1. Test Text-to-Speech")
    test_text = "Ahoj, jsem tvůj AI asistent a umím mluvit!"
    print(f"Text: {test_text}")
    audio_file = handler.text_to_speech(test_text)
    print(f"Vygenerováno: {audio_file}\n")

    # Přehrání (vyžaduje PyAudio)
    try_play = input("Chceš přehrát audio? (y/n): ")
    if try_play.lower() == 'y':
        handler.play_audio(audio_file)

    print("\n2. Test Speech-to-Text")
    test_stt = input("Chceš vyzkoušet rozpoznávání řeči? (y/n): ")
    if test_stt.lower() == 'y':
        recognized = handler.speech_to_text()
        if recognized:
            print(f"Rozpoznal jsem: {recognized}")
