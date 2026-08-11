from django.shortcuts import render

# Create your views here.
from django.conf import settings
from django.shortcuts import redirect
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .serializers import UserRegistrationSerializer
from django.contrib.auth.models import User

class HelloAPIView(APIView):

    def get(self, request):
        return Response({
            "message": "Hello from API"
        })


def google_login(request):
    google_auth_url = "https://accounts.google.com/o/oauth2/v2/auth"

    params = {
        "client_id": settings.GOOGLE_CLIENT_ID,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "consent",
    }

    query_string = "&".join(
        f"{key}={value}"
        for key, value in params.items()
    )

    return redirect(f"{google_auth_url}?{query_string}")
def add_numbers(a, b):
    return a + b
def get_payment_status(payment_service):
    return payment_service.check_payment()
def fetch_user_from_api():
    # Imagine this calls an external API
    return {
        "name": "John",
        "email": "john@example.com"
    }


def get_user_data():
    return fetch_user_from_api()
class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "username": request.user.username
        })
class RegisterAPIView(APIView):

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            return Response(
                {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )
class UserListAPIView(APIView):

    def get(self, request):
        users = User.objects.all()

        data = [
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
            }
            for user in users
        ]

        return Response(data)
class UserListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        users = User.objects.all()

        data = [
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
            }
            for user in users
        ]

        return Response(data)