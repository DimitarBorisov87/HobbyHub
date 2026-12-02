from django.db import models

from django.conf import settings


class Community(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=1000)
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_communities'
    )
    category = models.ForeignKey(
        'Category',
        on_delete=models.PROTECT,
        related_name='communities'
    )
    is_private = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='joined_communities',
        blank=True
    )

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, null=False, blank=False)
    slug = models.SlugField(max_length=100, unique=True, null=False, blank=False)
    description = models.TextField(blank=True)
    def __str__(self):
        return self.name
