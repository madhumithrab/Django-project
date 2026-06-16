from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from .models import User

@permission_classes([AllowAny])
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        print(f"User: {user}")  # Debugging line to check the user object

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(
                request,
                "accounts/login.html",
                {"error": "Invalid credentials"}
            )

    return render(request, "accounts/login.html")

@permission_classes([AllowAny])
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

@permission_classes([AllowAny])
def logout_view(request):
    logout(request)
    return redirect('login')