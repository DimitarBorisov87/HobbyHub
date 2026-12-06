from django.test import TestCase
from django.urls import reverse


class EventListViewTests(TestCase):
    def test_event_list_page_loads(self):
        response = self.client.get(reverse('events:event_list'))
        self.assertEqual(response.status_code, 200)

    def test_comment_create_requires_login(self):
        response = self.client.get(
            reverse('interactions:comment_create', kwargs={'event_pk': 1})
        )
        self.assertEqual(response.status_code, 302)
