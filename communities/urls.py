from django.urls import path
from .views import CommunityListView, CommunityCreateView, join_community, CommunityUpdateView, CommunityDeleteView

app_name = 'communities'

urlpatterns = [
    path('', CommunityListView.as_view(), name='community_list'),
    path('create/', CommunityCreateView.as_view(), name='community_create'),
    path('<int:pk>/edit/', CommunityUpdateView.as_view(), name='community_edit'),
    path('<int:pk>/delete/', CommunityDeleteView.as_view(), name='community_delete'),
    path('<int:pk>/join/', join_community, name='community_join'),
]