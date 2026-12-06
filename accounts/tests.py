from django.test import TestCase

from django.urls import reverse
from django.contrib.auth import get_user_model
from accounts.models import Profile


class RegistrationTests(TestCase):
    def test_registration_page_loads(self):
        response = self.client.get(reverse('accounts:register'))
        self.assertEqual(response.status_code, 200)


    def test_profile_requires_login(self):
        response = self.client.get(reverse('accounts:profile_edit'))
        self.assertEqual(response.status_code, 302)

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_profile_edit_redirects_after_login(self):
        User = get_user_model()
        user = User.objects.create_user(
            username='profiletest',
            password='testpass123'
        )
        Profile.objects.create(user=user)
        self.client.force_login(user)

        response = self.client.get(reverse('accounts:profile_edit'))
        self.assertEqual(response.status_code, 200)
