"""
Скрипт для запуска Telegram-бота.
"""
import os
import django
import requests
from time import sleep

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.conf import settings

TOKEN = settings.TELEGRAM_TOKEN
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"


def get_updates(offset=None):
    """Получает обновления от Telegram."""
    url = f"{BASE_URL}/getUpdates"
    params = {"timeout": 30}
    if offset:
        params["offset"] = offset
    response = requests.get(url, params=params)
    return response.json()


def send_message(chat_id, text):
    """Отправляет сообщение пользователю."""
    url = f"{BASE_URL}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})


def handle_start(chat_id):
    """Обрабатывает команду /start."""
    from users.models import User
    
    # Генерируем уникальный код для привязки
    code = f"habit_{chat_id}"
    
    send_message(chat_id, 
        f"👋 Привет! Я бот трекера привычек.\n\n"
        f"Чтобы привязать аккаунт, отправь POST-запрос на /api/telegram/ с полем:\n"
        f'{{"chat_id": "{chat_id}"}}\n\n'
        f"Твой chat_id: {chat_id}"
    )


def main():
    """Главный цикл бота."""
    print(f"🤖 Бот запущен! Токен: {TOKEN[:10]}...")
    offset = None
    
    while True:
        try:
            updates = get_updates(offset)
            
            if updates.get("ok") and updates.get("result"):
                for update in updates["result"]:
                    offset = update["update_id"] + 1
                    
                    if "message" in update:
                        message = update["message"]
                        chat_id = message["chat"]["id"]
                        text = message.get("text", "")
                        
                        if text == "/start":
                            handle_start(chat_id)
                        else:
                            send_message(chat_id, 
                                "Я пока принимаю только команду /start.\n"
                                "Используй её, чтобы получить свой chat_id для привязки аккаунта."
                            )
        except Exception as e:
            print(f"Ошибка: {e}")
        
        sleep(1)


if __name__ == "__main__":
    main()
