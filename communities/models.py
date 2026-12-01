from django.db import models

from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, null=False, blank=False)
    slug = models.SlugField(max_length=100, unique=True, null=False, blank=False)
    description = models.TextField(blank=True)
    def __str__(self):
        return self.name
