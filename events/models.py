from django.db import models
from django.conf import settings


class Event(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(max_length=2000)
    community = models.ForeignKey(
        'communities.Community',
        on_delete=models.CASCADE,
        related_name='events'
    )
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )
    start_date = models.DateTimeField()
    location = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    attendees = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='attending_events',
        blank=True
    )

    def __str__(self):
        return self.title
