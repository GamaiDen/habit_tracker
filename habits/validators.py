from rest_framework import serializers


def validate_habit(data):
    # Исключить одновременный выбор связанной привычки и вознаграждения
    if data.get('related_habit') and data.get('reward'):
        raise serializers.ValidationError('Нельзя одновременно выбрать связанную привычку и вознаграждение.')

    # Время выполнения не больше 120 секунд
    if data.get('duration') and data['duration'] > 120:
        raise serializers.ValidationError('Время выполнения не должно превышать 120 секунд.')

    # В связанные привычки только приятные
    if data.get('related_habit'):
        if not data['related_habit'].is_pleasant:
            raise serializers.ValidationError('Связанная привычка должна быть приятной.')

    # У приятной привычки не может быть вознаграждения или связанной привычки
    if data.get('is_pleasant'):
        if data.get('reward') or data.get('related_habit'):
            raise serializers.ValidationError('У приятной привычки не может быть вознаграждения или связанной привычки.')

    # Периодичность не реже 1 раза в 7 дней
    if data.get('period') and data['period'] > 7:
        raise serializers.ValidationError('Нельзя выполнять привычку реже, чем раз в 7 дней.')
