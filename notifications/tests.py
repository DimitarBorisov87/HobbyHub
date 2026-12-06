from django.test import TestCase

from django.urls import reverse


class NotificationListTests(TestCase):
    def test_notification_page_requires_login(self):
        response = self.client.get(reverse('notifications:notification_list'))
        self.assertEqual(response.status_code, 302)
