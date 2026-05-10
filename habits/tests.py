from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import User
from .models import Habit


class HabitTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email='test@test.com', username='test', password='test12345')
        self.client.force_authenticate(user=self.user)
        self.habit_url = reverse('habits-list')
        self.habit_data = {
            'place': 'Дом',
            'time': '08:00:00',
            'action': 'Зарядка',
            'duration': 60,
            'period': 1,
        }

    def test_create_habit(self):
        response = self.client.post(self.habit_url, self.habit_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Habit.objects.count(), 1)

    def test_get_my_habits(self):
        Habit.objects.create(user=self.user, place='Дом', time='08:00', action='Тест', duration=60)
        response = self.client.get(self.habit_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_get_public_habits(self):
        Habit.objects.create(user=self.user, place='Парк', time='09:00', action='Бег', duration=30, is_public=True)
        self.client.logout()
        response = self.client.get(reverse('public-habits'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_cannot_see_others_habits(self):
        other_user = User.objects.create_user(email='other@test.com', username='other', password='12345')
        Habit.objects.create(user=other_user, place='Офис', time='10:00', action='Работа', duration=120)
        response = self.client.get(self.habit_url)
        self.assertEqual(len(response.data['results']), 0)

    def test_delete_habit(self):
        habit = Habit.objects.create(user=self.user, place='Дом', time='08:00', action='Тест', duration=60)
        url = reverse('habits-detail', kwargs={'pk': habit.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_pagination(self):
        for i in range(7):
            Habit.objects.create(user=self.user, place=f'Место {i}', time='08:00', action=f'Дело {i}', duration=60)
        response = self.client.get(self.habit_url)
        self.assertEqual(len(response.data['results']), 5)
        self.assertIsNotNone(response.data['next'])

    def test_invalid_duration(self):
        data = {**self.habit_data, 'duration': 200}
        response = self.client.post(self.habit_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_related_habit_must_be_pleasant(self):
        data = {**self.habit_data, 'related_habit': '999'}  # несуществующая привычка
        response = self.client.post(self.habit_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
