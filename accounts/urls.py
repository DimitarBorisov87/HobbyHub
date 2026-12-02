from django.urls import path
from .views import ProfileUpdateView, RegisterView


app_name = 'accounts'

urlpatterns = [
    path('profile/edit/', ProfileUpdateView.as_view(), name='profile_edit'),
    path('register/', RegisterView.as_view(), name='register'),
]