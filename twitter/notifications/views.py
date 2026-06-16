from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import (
    api_view,
    permission_classes
)

from rest_framework.permissions import (
    IsAuthenticated
)

from rest_framework.response import (
    Response
)

from .models import Notification

from .serializers import (
    NotificationSerializer
)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def notifications_list(request):

    print(f"Request user: {request.user.id}")  # Debugging line to check the request user

    notifications = Notification.objects.filter(
        recipient=request.user.id
    )


    print(f"Notifications: {notifications}")  # Debugging line to check the notifications queryset

    serializer = NotificationSerializer(
        notifications,
        many=True
    )

    return Response(serializer.data)