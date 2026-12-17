from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .helpers import serializer_response
from .serializers import RegisterSerializer, UserSerializer

class RegisterView(APIView):
    """POST /api/register/ - create an account. Public."""

    permission_classes = [permissions.AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        return serializer_response(
            serializer,
            success_status=201
        )
    
class LoginView(TokenObtainPairView):
    """POST /api/login/ - returns access and refresh tokens."""
    
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

class MeView(APIView):
    """GET /api/me/ - return the logged-in user's details."""

    def get(self, request):
        return Response(UserSerializer(request.user).data)