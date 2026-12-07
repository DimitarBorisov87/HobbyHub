from django import forms
from .models import Notification


class NotificationForm(forms.ModelForm):
    class Meta:
        model = Notification
        fields = ['message']
        labels = {
            'message': 'Notification message',
        }

        help_texts = {
            'message': 'Write a short message (maximum 255 characters).',
        }

        widgets = {
            'message': forms.TextInput(attrs={
                'placeholder': 'Enter notification message...'
            }),
        }