import requests

BOT_TOKEN = 'YOUR_BOT_TOKEN'
CHAT_ID = 'YOUR_CHAT_ID'
TEXT = 'Your Bot is Not Secure'

requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", params={
    "chat_id": CHAT_ID,
    "text": TEXT
})
