import os
from pyrogram import Client, filters

# Отримуємо змінні середовища
API_ID = int(os.getenv("API_ID", "12345"))  # треба замінити на свій api_id
API_HASH = os.getenv("API_HASH", "your_api_hash")  # замінити на свій api_hash
SESSION = os.getenv("SESSION", "krisyuk")

GROUP_A = os.getenv("GROUP_A")  # група-джерело
GROUP_B = os.getenv("GROUP_B")  # група-приймач

app = Client(SESSION, api_id=API_ID, api_hash=API_HASH)

@app.on_message(filters.group)
async def forward_message(client, message):
    if GROUP_A and GROUP_B:
        if str(message.chat.id) == str(GROUP_A):
            await app.send_message(int(GROUP_B), message.text)

if __name__ == "__main__":
    if not GROUP_A or not GROUP_B:
        print("⚠️ GROUP_A / GROUP_B не задані. Бот покаже список груп після логіну...")
    app.run()
