from django.urls import path
from .views import follow_user, unfollow_user, users_list

urlpatterns = [
    path('follow/<str:username>/', follow_user),
    path('unfollow/<str:username>/', unfollow_user),
    path('users/', users_list),
   # path('feed/', feed),
]