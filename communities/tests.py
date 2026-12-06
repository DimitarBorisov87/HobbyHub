from django.test import TestCase
from django.urls import reverse

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from .models import Category


class CommunityListTests(TestCase):
    def test_community_list_page_loads(self):
        response = self.client.get(reverse('communities:community_list'))
        self.assertEqual(response.status_code, 200)

    def test_community_create_requires_login(self):
        response = self.client.get(reverse('communities:community_create'))
        self.assertEqual(response.status_code, 302)


class CommunityCreateTests(TestCase):
    def test_moderator_can_open_create_page(self):
        User = get_user_model()
        moderator = User.objects.create_user(
            username='moderator_test',
            password='testpass123'
        )

        group, created = Group.objects.get_or_create(
            name='Community Moderators'
        )
        moderator.groups.add(group)

        self.client.force_login(moderator)

        response = self.client.get(reverse('communities:community_create'))
        self.assertEqual(response.status_code, 200)

    def test_regular_member_cannot_open_create_page(self):
        User = get_user_model()
        member = User.objects.create_user(
            username='member_test',
            password='testpass123'
        )

        group, created = Group.objects.get_or_create(
            name='Community Members'
        )
        member.groups.add(group)

        self.client.force_login(member)

        response = self.client.get(reverse('communities:community_create'))
        self.assertEqual(response.status_code, 403)
