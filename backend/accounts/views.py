from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import RegisterSerializer, UserSerializer
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import LoginSerializer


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

class LoginView(APIView):

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data['user']

            token, created = Token.objects.get_or_create(
                user=user
            )

            return Response({
                'message': 'Login successful!',
                'token': token.key,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                }
            }, status=status.HTTP_200_OK)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )