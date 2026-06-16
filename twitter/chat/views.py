from django.shortcuts import render

# Create your views here.
from django.db.models import Q

from django.shortcuts import (
    get_object_or_404
)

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

from accounts.models import User

from .models import Message

from .serializers import (
    MessageSerializer
)


@api_view(["POST"])
@permission_classes([IsAuthenticated])

def send_message(
    request,
    username
):

    receiver = get_object_or_404(
        User,
        username=username
    )

    print(username)
    print(request.user)

    text = request.data.get(
        "text"
    )

    if not text:

        return Response(
            {
                "error":
                "Message required"
            },

            status=400
        )
    
    print(receiver)

    message = Message.objects.create(

        sender=request.user,

        receiver=receiver,

        text=text

    )

    serializer = MessageSerializer(
        message
    )

    return Response(
        serializer.data
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])

def chat(
    request,
    username
):

    other_user = get_object_or_404(
        User,
        username=username
    )

    messages = Message.objects.filter(

        Q(
            sender=request.user,

            receiver=other_user
        )

        |

        Q(
            sender=other_user,

            receiver=request.user
        )

    )

    serializer = MessageSerializer(

        messages,

        many=True

    )

    return Response(
        serializer.data
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])

def inbox(
    request
):

    users = User.objects.filter(

        Q(
            sent_messages__receiver=request.user
        )

        |

        Q(
            received_messages__sender=request.user
        )

    ).distinct()

    data = []

    for user in users:

        data.append(

            {

                "id": user.id,

                "username":
                user.username

            }

        )

    return Response(
        data
    )