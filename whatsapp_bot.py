"""
WhatsApp Bot - Integrace s WhatsApp přes Twilio
"""
import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
from ai_core import AIAgent
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Inicializace AI agenta
agent = AIAgent()

# Twilio konfigurace
twilio_client = Client(
    os.getenv('TWILIO_ACCOUNT_SID'),
    os.getenv('TWILIO_AUTH_TOKEN')
)

# Slovník pro ukládání konverzací podle telefonních čísel
conversations = {}


@app.route('/whatsapp', methods=['POST'])
def whatsapp_webhook():
    """
    Webhook endpoint pro příchozí WhatsApp zprávy
    """
    # Získej data ze zprávy
    incoming_msg = request.values.get('Body', '').strip()
    sender = request.values.get('From', '')

    print(f"📱 Zpráva od {sender}: {incoming_msg}")

    # Vytvoř nebo získej agenta pro tohoto uživatele
    if sender not in conversations:
        conversations[sender] = AIAgent()

    user_agent = conversations[sender]

    # Speciální příkazy
    if incoming_msg.lower() == '/reset':
        user_agent.reset_conversation()
        reply_text = "Konverzace byla resetována. Můžeme začít znovu! 🔄"
    elif incoming_msg.lower() == '/help':
        reply_text = """
🤖 AI Agent Nápověda:

Prostě mi napiš cokoliv a já odpovím!

Příkazy:
/reset - Resetuje konverzaci
/help - Zobrazí tuto nápovědu
        """
    else:
        # Získej odpověď od AI
        reply_text = user_agent.chat(incoming_msg)

    # Odešli odpověď přes Twilio
    resp = MessagingResponse()
    resp.message(reply_text)

    print(f"🤖 Odpověď: {reply_text}")

    return str(resp)


@app.route('/send', methods=['POST'])
def send_message():
    """
    Endpoint pro odesílání zpráv (pro testování)
    """
    to_number = request.json.get('to')
    message = request.json.get('message')

    try:
        msg = twilio_client.messages.create(
            body=message,
            from_=os.getenv('TWILIO_WHATSAPP_NUMBER'),
            to=f'whatsapp:{to_number}'
        )
        return {'status': 'success', 'sid': msg.sid}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return {'status': 'ok', 'active_conversations': len(conversations)}


if __name__ == '__main__':
    print("🚀 Spouštím WhatsApp bota...")
    print("📱 Webhook URL: http://localhost:5000/whatsapp")
    print("\nPro produkci použijte ngrok pro veřejnou URL:")
    print("  ngrok http 5000")
    print("\nPak nastavte webhook v Twilio konzoli\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
