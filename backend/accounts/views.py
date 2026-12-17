from django.contrib.auth import authenticate, logout
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .serializers import RegisterSerializer


# REGISTER
@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "message": "Registration successful!",
                "user": serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# LOGIN
@api_view(["POST"])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is not None:
        from rest_framework.authtoken.models import Token

        token, created = Token.objects.get_or_create(user=user)

        return Response(
            {
                "message": "Login successful!",
                "token": token.key,
                "username": user.username,
                "email": user.email
            },
            status=status.HTTP_200_OK
        )

    return Response(
        {"error": "Invalid username or password."},
        status=status.HTTP_401_UNAUTHORIZED
    )


# LOGOUT
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_view(request):
    request.user.auth_token.delete()

    return Response(
        {"message": "Logout successful!"},
        status=status.HTTP_200_OK
    )


# DASHBOARD
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def dashboard(request):
    return Response(
        {
            "message": "Welcome to your dashboard!",
            "username": request.user.username,
            "email": request.user.email
        },
        status=status.HTTP_200_OK
    )
