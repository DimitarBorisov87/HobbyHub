from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'description',
            'community',
            'organizer',
            'start_date',
            'location',
        ]
        read_only_fields = ['id', 'organizer']