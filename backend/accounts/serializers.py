
from django.contrib.auth import get_user_model
from rest_framework import serializers

from .helpers import (
    create_account,
    get_display_name,
    validate_password_match,
    validate_password_strength,
    validate_unique_email,
)

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'password2']

    def validate_email(self, value):
        return validate_unique_email(value)

    def validate_password(self, value):
        return validate_password_strength(value)

    def validate(self, attrs):
        return validate_password_match(attrs)

    def create(self, validated_data):
        return create_account(validated_data)


class UserSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'full_name',
        ]

    def get_full_name(self, obj):
        return get_display_name(obj)
