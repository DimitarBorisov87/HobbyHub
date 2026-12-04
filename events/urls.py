from django.urls import path
from .views import EventListView, EventCreateView, EventDetailView, EventListAPIView

app_name = 'events'

urlpatterns = [
    path('', EventListView.as_view(), name='event_list'),
    path('create/', EventCreateView.as_view(), name='event_create'),
    path('<int:pk>/', EventDetailView.as_view(), name='event_detail'),
    path('api/', EventListAPIView.as_view(), name='event_api'),
]
