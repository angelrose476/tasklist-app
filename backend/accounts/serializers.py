
from django.contrib.auth import get_user_model
from rest_framework import serializers

from .helpers import (
    validate_email,
    validate_password,
    validate_password_match,
    create_user,
)

User = get_user_model()

from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework.exceptions import AuthenticationFailed


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            username=attrs["username"],
            password=attrs["password"],
        )
        if not user:
            raise AuthenticationFailed("Invalid username or password.")
        attrs["user"] = user
        return attrs

class RegisterSerializer(serializers.ModelSerializer):
    """Checks registration data and creates a user."""

    email = serializers.EmailField(required=True)

    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    password2 = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'password2']

    def validate_email(self, value):
        return validate_email(value)

    def validate_password(self, value):
        return validate_password(value)

    def validate(self, attrs):
        validate_password_match(
            attrs['password'],
            attrs['password2']
        )
        return attrs

    def create(self, validated_data):
        return create_user(validated_data)


class UserSerializer(serializers.ModelSerializer):
    """The safe public information about a user (no password)."""

    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'full_name'
        ]

    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username
