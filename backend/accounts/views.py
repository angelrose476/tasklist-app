from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import RegisterSerializer, UserSerializer


class RegisterView(generics.CreateAPIView):
    """POST /api/auth/register/ - create an account. Public."""
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    # Without this, an old or expired token left in the browser would make
    # registration fail with "401 token not valid".
    authentication_classes = []


class LoginView(TokenObtainPairView):
    """POST /api/auth/login/ - returns {access, refresh}. Public."""
    permission_classes = [permissions.AllowAny]
    authentication_classes = []


class MeView(APIView):
    """GET /api/auth/me/ - the logged-in user."""
    def get(self, request):
        return Response(UserSerializer(request.user).data)