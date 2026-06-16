from django.urls import path

from .views import (

    send_message,

    chat,

    inbox

)

urlpatterns = [

    path(

        "send/<str:username>/",

        send_message

    ),

    path(

        "conversation/<str:username>/",

        chat

    ),

    path(

        "inbox/",

        inbox

    ),

]