from django.urls import path
from .views import CommunityListView, CommunityCreateView, join_community

app_name = 'communities'

urlpatterns = [
    path('', CommunityListView.as_view(), name='community_list'),
    path('create/', CommunityCreateView.as_view(), name='community_create'),
    path('<int:pk>/join/', join_community, name='community_join'),
]