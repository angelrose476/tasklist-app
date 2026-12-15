from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers
from django.contrib.auth import authenticate

from .helpers import (
    validate_email,
    validate_password,
    validate_password_match,
    validated_password_match,
    create_user,
)

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    """Checks the registration form and creates the user with a hashed password."""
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
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError('An account with this email already exists.')
        return value
    def validate_password(self, value):
        # Runs Django's password rules (length, too common, all numbers...).
        password_validation.validate_password(value)
        return value
    def validate(self, attrs):
        validate_password_match(
           attrs['password'],
           attrs['password2']
        )
        raise serializers.ValidationError({'password2': 'Passwords do not match.'}
        )
        return attrs
    def create(self, validated_data):
        validated_data.pop('password2')
        # create_user() hashes the password. Never save a raw password.
        return User.objects.create_user(**validated_data)
    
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

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )
    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        user = authenticate(
            username=username,
            password=password
        )
        if not user:
            raise serializers.ValidationError(
                "Invalid username or password."
            )

        if not user.is_active:
            raise serializers.ValidationError(
                "This account is inactive."
            )

        data['user'] = user
        return data