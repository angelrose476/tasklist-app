from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import RegisterSerializer, UserSerializer

class RegisterView(generics.CreateAPIView):
    """POST /api/register/ - create an account. Public."""
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    # Without this, an old or expired token left in the browser would make
    # registration fail with "401 token not valid".
    authentication_classes = []
class LoginView(TokenObtainPairView):
    """POST /api/login/ - returns {access, refresh}. Public."""
    permission_classes = [permissions.AllowAny]
    authentication_classes = []
class MeView(APIView):
    """GET /api/me/ - the logged-in user (the frontend shows the name in the navbar)."""

    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        return Response(UserSerializer(request.user).data)