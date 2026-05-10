"""
Ручное описание эндпоинтов для Swagger.
"""
from drf_yasg import openapi


# Схема для Telegram эндпоинта
telegram_schema = {
    'post': {
        'operation_summary': 'Привязать Telegram',
        'operation_description': 'Привязывает Telegram аккаунт к пользователю по chat_id.',
        'tags': ['users'],
        'request_body': openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['chat_id'],
            properties={
                'chat_id': openapi.Schema(type=openapi.TYPE_STRING, description='Telegram Chat ID')
            }
        ),
        'responses': {
            200: openapi.Response('Успешно', openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={'message': openapi.Schema(type=openapi.TYPE_STRING)}
            )),
            400: openapi.Response('Ошибка', openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={'error': openapi.Schema(type=openapi.TYPE_STRING)}
            )),
        }
    }
}
