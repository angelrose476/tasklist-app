
from django.contrib.auth import get_user_model
from rest_framework import serializers
<<<<<<< HEAD

from .helpers import (
    validate_email,
    validate_password,
    validate_password_match,
    create_user,
)

User = get_user_model()


=======
from django.contrib.auth import authenticate

User = get_user_model()

>>>>>>> b65e1da0e144d11e9fdc753197ab157aafa8b59a
class RegisterSerializer(serializers.ModelSerializer):
    """Checks registration data and creates a user."""

    email = serializers.EmailField(required=True)
<<<<<<< HEAD

    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    password2 = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )
=======
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, style={'input_type': 'password'})
>>>>>>> b65e1da0e144d11e9fdc753197ab157aafa8b59a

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
<<<<<<< HEAD
        return create_user(validated_data)


=======
        validated_data.pop('password2')
        # create_user() hashes the password. Never save a raw password.
        return User.objects.create_user(**validated_data)
    
>>>>>>> b65e1da0e144d11e9fdc753197ab157aafa8b59a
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
<<<<<<< HEAD
=======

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
>>>>>>> b65e1da0e144d11e9fdc753197ab157aafa8b59a
