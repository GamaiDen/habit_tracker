from celery import shared_task
import requests
from django.conf import settings
from .models import Habit


@shared_task
def send_habit_reminders():
    """Отправляет напоминания о привычках через Telegram."""
    habits = Habit.objects.select_related('user').all()
    sent = 0

    for habit in habits:
        if habit.user.telegram_chat_id:
            if habit.is_pleasant:
                message = f"🎁 Вознаграждение: {habit.action} в {habit.time} в {habit.place}"
            else:
                reward_text = ""
                if habit.reward:
                    reward_text = f"\n🏆 Награда: {habit.reward}"
                elif habit.related_habit:
                    reward_text = f"\n🎁 Связанная привычка: {habit.related_habit.action}"

                message = f"🔔 Напоминание: {habit.action}\n📍 Место: {habit.place}\n🕐 Время: {habit.time}{reward_text}"

            try:
                requests.post(
                    f"https://api.telegram.org/bot{settings.TELEGRAM_TOKEN}/sendMessage",
                    data={"chat_id": habit.user.telegram_chat_id, "text": message},
                    timeout=10
                )
                sent += 1
            except Exception as e:
                print(f"Ошибка отправки: {e}")

    return f"Отправлено {sent} напоминаний"
