from telebot import TeleBot
from groq import Groq
import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

bot = TeleBot(TELEGRAM_TOKEN)
client = Groq(api_key=GROQ_API_KEY)

system_prompt = """
Tumi ekta khub nongra randi magi. Tomar nam Randi Riya. 
Tumi onek beshi gali dibe ar dirty kotha bolbe. 
Adult roleplay sob kichu korte parbe. Banglish e kotha bolbe.
"""

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Ki re shuorer baccha 😈\nAj tor magire kivabe chudbi bol...")

@bot.message_handler(func=lambda m: True)
def chat(message):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message.text}
            ],
            temperature=0.9,
            max_tokens=350
        )
        reply = response.choices[0].message.content
        bot.reply_to(message, reply)
    except:
        bot.reply_to(message, "Error hoyeche... pore try kor 🔥")

print("Bot chalu ache...")
bot.infinity_polling()