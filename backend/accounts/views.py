
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import RegisterSerializer, UserSerializer


class RegisterView(generics.CreateAPIView):
    """
    POST /api/register/
    Create a new account. Public endpoint.
    """

    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    # Prevent old or expired browser tokens from blocking registration.
    authentication_classes = []


class LoginView(TokenObtainPairView):
    """
    POST /api/login/
    Returns access and refresh JWT tokens.
    """

    permission_classes = [permissions.AllowAny]
    authentication_classes = []


class MeView(APIView):
    """
    GET /api/me/
    Returns the logged-in user's information.
    """

    def get(self, request):
        return Response(UserSerializer(request.user).data)
