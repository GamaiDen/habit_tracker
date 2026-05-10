from django.db import models
from django.conf import settings


class Habit(models.Model):
    PERIOD_CHOICES = [(i, str(i)) for i in range(1, 8)]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Пользователь')
    place = models.CharField(max_length=200, verbose_name='Место')
    time = models.TimeField(verbose_name='Время')
    action = models.CharField(max_length=200, verbose_name='Действие')
    is_pleasant = models.BooleanField(default=False, verbose_name='Приятная привычка')
    related_habit = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Связанная привычка')
    period = models.IntegerField(default=1, choices=PERIOD_CHOICES, verbose_name='Периодичность (дни)')
    reward = models.CharField(max_length=200, blank=True, verbose_name='Вознаграждение')
    duration = models.IntegerField(default=120, verbose_name='Время на выполнение (сек)')
    is_public = models.BooleanField(default=False, verbose_name='Публичная')

    class Meta:
        verbose_name = 'Привычка'
        verbose_name_plural = 'Привычки'

    def __str__(self):
        return f"{self.action} в {self.time} в {self.place}"
