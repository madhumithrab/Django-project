from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from accounts.models import User
from notifications.models import Notification
from .models import Follow

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)

    follow = Follow.objects.get_or_create(
        follower=request.user,
        following=user_to_follow
    )

    print(f"Follow object: {follow}")  # Debugging line to check the follow object
    
    if follow[1]:  # follow[1] is True if the object was created, False if it already existed

        Notification.objects.create(

         recipient=user_to_follow,

         sender=request.user,

         notification_type='follow'

        )
    else:
        pass

    return Response({"message": "followed"})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def unfollow_user(request, username):
    user_to_unfollow = get_object_or_404(User, username=username)

    Follow.objects.filter(
        follower=request.user,
        following=user_to_unfollow
    ).delete()

    return Response({"message": "unfollowed"})


@api_view(["POST"])
@permission_classes([AllowAny])
def users_list(request):
    print(f"Request user: {request.user}")  # Debugging line to check the request user

    print(f"Request user ID: {request.user.id}")  # Debugging line to check
    current_user = request.user if request.user.is_authenticated else None

    users = User.objects.all()

    if current_user:
        users = users.exclude(id=current_user.id)
    data = []
    for user in users:
        is_following = Follow.objects.filter(
            follower=current_user,
            following=user
        ).exists()

        print(f"User: {user.username}, Is Following: {is_following}")  # Debugging line to check following status

        data.append({
            "id": user.id,
            "username": user.username,
            "is_following": is_following
        })


    print(f"Response data: {data}")  # Debugging line to check the response data
    return Response(data)