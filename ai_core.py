"""
AI Core - Hlavní logika AI agenta
"""
import os
from typing import List, Dict
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class AIAgent:
    def __init__(self, personality_prompt: str = None):
        """
        Inicializace AI agenta

        Args:
            personality_prompt: Vlastní prompt definující osobnost agenta
        """
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.conversation_history: List[Dict] = []

        # Defaultní personality - můžete upravit podle sebe
        self.system_prompt = personality_prompt or """
        Jsi osobní AI asistent. Komunikuješ přirozeně česky, jako kamarád.

        Tvoje vlastnosti:
        - Odpovídáš stručně a jasně
        - Používáš přirozený, neformální jazyk
        - Pamatuješ si kontext konverzace
        - Jsi užitečný a přátelský
        - Když nevíš odpověď, přiznej to

        DŮLEŽITÉ: Vždy se chovej jako reálný člověk, ne jako bot.
        """

    def chat(self, message: str) -> str:
        """
        Odešli zprávu agentovi a získej odpověď

        Args:
            message: Zpráva od uživatele

        Returns:
            Odpověď agenta
        """
        # Přidej zprávu do historie
        self.conversation_history.append({
            "role": "user",
            "content": message
        })

        # Sestav kompletní konverzaci
        messages = [
            {"role": "system", "content": self.system_prompt}
        ] + self.conversation_history

        try:
            # Zavolej OpenAI API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Levnější model pro prototyp
                messages=messages,
                temperature=0.8,  # Trochu kreativity
                max_tokens=500
            )

            # Získej odpověď
            reply = response.choices[0].message.content

            # Přidej odpověď do historie
            self.conversation_history.append({
                "role": "assistant",
                "content": reply
            })

            return reply

        except Exception as e:
            return f"Chyba při komunikaci s AI: {str(e)}"

    def reset_conversation(self):
        """Vymaž historii konverzace"""
        self.conversation_history = []

    def get_conversation_summary(self) -> str:
        """Vrať shrnutí konverzace"""
        if not self.conversation_history:
            return "Žádná konverzace zatím neproběhla."

        summary = f"Celkem zpráv: {len(self.conversation_history)}\n\n"
        for msg in self.conversation_history[-6:]:  # Posledních 6 zpráv
            role = "Ty" if msg["role"] == "user" else "Agent"
            summary += f"{role}: {msg['content'][:100]}...\n"

        return summary


if __name__ == "__main__":
    # Testování
    print("🤖 AI Agent Test\n")

    agent = AIAgent()

    print("Napište 'konec' pro ukončení\n")

    while True:
        user_input = input("Ty: ")

        if user_input.lower() in ['konec', 'exit', 'quit']:
            print("Nashledanou!")
            break

        response = agent.chat(user_input)
        print(f"Agent: {response}\n")
