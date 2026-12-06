from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from communities.models import Category, Community
from .models import Event
from django.utils import timezone
from datetime import timedelta

from django.contrib.auth.models import Group
from django.contrib.auth import get_user_model


class EventDetailViewTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )

        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category'
        )

        self.community = Community.objects.create(
            name='Test Community',
            description='A test community',
            creator=self.user,
            category=self.category
        )

        self.event = Event.objects.create(
            title='Test Event',
            description='A test event',
            community=self.community,
            organizer=self.user,
            start_date=timezone.now() + timedelta(days=1),
            location='Sofia'
        )

    def test_event_detail_page_loads(self):
        response = self.client.get(
            reverse('events:event_detail', kwargs={'pk': self.event.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_event_list_page_loads(self):
        response = self.client.get(reverse('events:event_list'))
        self.assertEqual(response.status_code, 200)


class EventAPITests(TestCase):
    def test_event_api_returns_200(self):
        response = self.client.get('/events/api/')
        self.assertEqual(response.status_code, 200)


class EventCreatePermissionTests(TestCase):
    def test_regular_member_cannot_open_create_page(self):
        User = get_user_model()
        member = User.objects.create_user(
            username='member_event_test',
            password='testpass123'
        )

        group, created = Group.objects.get_or_create(
            name='Community Members'
        )
        member.groups.add(group)

        self.client.force_login(member)

        response = self.client.get(reverse('events:event_create'))
        self.assertEqual(response.status_code, 403)
