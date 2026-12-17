from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .helpers import serializer_response
from .serializers import RegisterSerializer, UserSerializer

class RegisterView(generics.CreateAPIView):
    """POST /api/auth/register/ - create an account. Public."""

    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    authentication_classes = []
    
class LoginView(TokenObtainPairView):
    """POST /api/auth/login/ - returns access and refresh tokens."""
    
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

class MeView(APIView):
    """GET /api/auth/me/ - return the logged-in user's details."""

    def get(self, request):
        return Response(UserSerializer(request.user).data)