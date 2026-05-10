# Habit Tracker - Трекер полезных привычек

API для трекера привычек с Telegram-уведомлениями.

## Функциональность
- Регистрация и авторизация (JWT)
- CRUD для привычек
- Публичные привычки (просмотр)
- Telegram-бот для напоминаний
- Celery + Celery Beat (периодические задачи)
- Пагинация (5 на страницу)
- Валидаторы привычек (5 правил)
- CORS (доступ с frontend)
- Swagger документация

## Установка
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

