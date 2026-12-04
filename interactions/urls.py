from django.urls import path
from .views import CommentCreateView, CommentDeleteView

app_name = 'interactions'

urlpatterns = [
    path('events/<int:event_pk>/comment/', CommentCreateView.as_view(), name='comment_create'),
    path('comments/<int:pk>/delete/', CommentDeleteView.as_view(), name='comment_delete'),
]