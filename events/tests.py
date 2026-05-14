from django.test import TestCase
from django.contrib.auth.models import User
from .models import Event

class EventModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
    
    def test_event_creation_and_budget_prediction(self):
        event = Event.objects.create(
            user=self.user,
            name='Test Wedding',
            date='2026-06-01',
            time='18:00',
            venue='Grand Hall',
            budget=10000,
            guest_count=100
        )
        self.assertEqual(event.name, 'Test Wedding')
        self.assertEqual(event.predicted_budget, 80000) # 100 * 800
