from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
   return HttpResponse("Hello Django!")
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Tweet
from follows.models import Follow

from .serializers import TweetSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_tweet(request):
    serializer = TweetSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['GET'])
def list_tweets(request):
    tweets = Tweet.objects.select_related('user').order_by('-created_at')
    return Response(TweetSerializer(tweets, many=True).data)




@api_view(['GET'])
@permission_classes([IsAuthenticated])
def feed(request):
    following_ids = Follow.objects.filter(
        follower=request.user
    ).values_list('following', flat=True)

    tweets = Tweet.objects.filter(
        user__in=following_ids
    ).order_by('-created_at')

    return Response(TweetSerializer(tweets, many=True).data)
    