from django.urls import path
from .views import follow_user, unfollow_user

urlpatterns = [
    path('follow/<str:username>/', follow_user),
    path('unfollow/<str:username>/', unfollow_user),
   # path('feed/', feed),
]