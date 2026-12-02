from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class Comment(models.Model):
    content = models.TextField(max_length=1000)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    community = models.ForeignKey(
        'communities.Community',
        on_delete=models.CASCADE,
        related_name='comments',
        null=True,
        blank=True
    )
    event = models.ForeignKey(
        'events.Event',
        on_delete=models.CASCADE,
        related_name='comments',
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if bool(self.community) == bool(self.event):
            raise ValidationError(
                'A comment must belong to exactly one community or event.'
            )

    def __str__(self):
        return f'Comment by {self.author}'
