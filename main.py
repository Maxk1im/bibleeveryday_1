import os
import random
import requests
from openai import OpenAI

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")  # @channel or ID
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

def get_bible_verse():
    # Ukrainian translation from bible-api.com (але він не має повного перекладу укр, тому краще API.Bible)
    refs = ["john 3:16", "psalm 23:1", "philippians 4:13", "romans 8:28", "matthew 5:9"]
    ref = random.choice(refs)
    url = f"https://bible-api.com/{ref}?translation=ukr"
    r = requests.get(url)
    data = r.json()
    return f"{data['reference']} – {data['text']}"

def generate_reflection(verse):
    prompt = f"Напиши короткий духовний роздум (2-3 речення) українською мовою до цього біблійного вірша: {verse}"
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content

def post_to_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def main():
    verse = get_bible_verse()
    reflection = generate_reflection(verse)
    message = f"📖 {verse}\n\n💭 {reflection}"
    post_to_telegram(message)

if __name__ == "__main__":
    main()
