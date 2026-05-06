from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_tweet),
    path('', views.list_tweets),
]