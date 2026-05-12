import os
import json
import datetime
import requests

# Load environment variables (GitHub Actions provides them directly)
BOT_TOKEN = os.getenv('BOT_TOKEN')
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')

if not BOT_TOKEN or not OPENROUTER_API_KEY:
    print("Error: BOT_TOKEN or OPENROUTER_API_KEY not found in environment variables.")
    exit(1)

TELEGRAM_API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
OPENROUTER_API_BASE = "https://openrouter.ai/api/v1"

# Load channels from channels.json
def load_channels():
    try:
        with open('channels.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: channels.json not found.")
        return []

CHANNELS = load_channels()

def get_current_day_of_year_ist():
    # GitHub Actions runs in UTC, cron '30 0 * * *' is 00:30 UTC, which is 6:00 AM IST.
    # So, we need to get the day of the year for 6:00 AM IST.
    # datetime.datetime.utcnow() gives current UTC time.
    # Adding 5 hours and 30 minutes to UTC time gives IST.
    utc_now = datetime.datetime.utcnow()
    ist_now = utc_now + datetime.timedelta(hours=5, minutes=30)
    return ist_now.timetuple().tm_yday

def generate_quote(style_type):
    print(f"Generating quote for style: {style_type}")
    model_to_use = "openai/gpt-oss-20b" # Default to gpt-oss
    # Fallback models if gpt-oss is unavailable or incompatible
    fallback_models = ["meta-llama/llama-3.1-70b-instruct:free", "google/gemini-2.0-flash-exp:free"]

    # Prompt for Style A
    prompt_a = "Generate a single, short, and sweet Tamil motivational quote for TNPSC students. The quote should be inspiring and encouraging, focusing on perseverance and success in studies. Do not include any additional text or explanation, just the quote."

    # Prompt for Style B
    prompt_b = "Generate a short and sweet Tamil motivational quote for TNPSC students, followed by 1-2 empathetic lines in Tamil acknowledging common struggles like loneliness, memory loss, or exam pressure. The empathetic lines should comfort their heavy heart. Do not include any additional text or explanation, just the quote and empathetic lines."

    prompt = prompt_a if style_type == 'A' else prompt_b

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": model_to_use,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(f"{OPENROUTER_API_BASE}/chat/completions", headers=headers, json=data)
        response.raise_for_status() # Raise an exception for HTTP errors
        result = response.json()
        return result['choices'][0]['message']['content'].strip()
    except requests.exceptions.RequestException as e:
        print(f"Error calling OpenRouter API with {model_to_use}: {e}")
        print("Attempting with fallback models...")
        for fallback_model in fallback_models:
            try:
                data["model"] = fallback_model
                response = requests.post(f"{OPENROUTER_API_BASE}/chat/completions", headers=headers, json=data)
                response.raise_for_status()
                result = response.json()
                print(f"Successfully generated quote with fallback model: {fallback_model}")
                return result['choices'][0]['message']['content'].strip()
            except requests.exceptions.RequestException as e_fallback:
                print(f"Error calling OpenRouter API with {fallback_model}: {e_fallback}")
        return None

def send_telegram_message(chat_id, text):
    payload = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'HTML'
    }
    try:
        response = requests.post(TELEGRAM_API_URL, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error sending message to {chat_id}: {e}")
        return None

def main():
    day_of_year = get_current_day_of_year_ist()
    style_type = 'A' if day_of_year % 2 != 0 else 'B' # Odd days for Style A, Even for Style B

    quote_text = generate_quote(style_type)

    if quote_text:
        full_message = f"{quote_text}\n\n<a href=\"http://employmenttamil.in\">Employment Tamil</a>"
        for channel in CHANNELS:
            print(f"Sending message to {channel}...")
            result = send_telegram_message(channel, full_message)
            if result and result.get('ok'):
                print(f"Successfully sent to {channel}")
            else:
                print(f"Failed to send to {channel}")
    else:
        print("Could not generate quote. Exiting.")

if __name__ == '__main__':
    print("Starting daily quote generation and sending...")
    main()
