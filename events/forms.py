from django import forms
from .models import Event


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'community', 'start_date', 'location']
        labels = {
            'title': 'Event title',
            'description': 'Event details',
            'community': 'Related community',
            'start_date': 'Date and time',
            'location': 'Event location',
        }

    def clean_start_date(self):
        from django.utils import timezone

        start_date = self.cleaned_data.get('start_date')

        if start_date and start_date <= timezone.now():
            raise forms.ValidationError(
                'Event date must be in the future.'
            )

        return start_date