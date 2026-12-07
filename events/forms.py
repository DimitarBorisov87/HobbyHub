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

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter an event title'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the event...'
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Enter the event location'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.pk:
            self.fields['community'].disabled = True

    def clean_start_date(self):
        from django.utils import timezone

        start_date = self.cleaned_data.get('start_date')

        if start_date and start_date <= timezone.now():
            raise forms.ValidationError(
                'Event date must be in the future.'
            )

        return start_date

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if len(title.strip()) < 3:
            raise forms.ValidationError(
                'Event title must contain at least 3 characters.'
            )

        return title


