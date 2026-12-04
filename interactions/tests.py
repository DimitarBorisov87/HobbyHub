from django.test import TestCase

from django.test import TestCase
from django.urls import reverse


class EventListViewTests(TestCase):
    def test_event_list_page_loads(self):
        response = self.client.get(reverse('events:event_list'))
        self.assertEqual(response.status_code, 200)
