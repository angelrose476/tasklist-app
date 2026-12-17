
from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

User = get_user_model()


def validate_unique_email(value):
    if User.objects.filter(email__iexact=value).exists():
        raise serializers.ValidationError(
            'An account with this email already exists.'
        )
    return value


def validate_password_strength(value):
    password_validation.validate_password(value)
    return value


def validate_password_match(attrs):
    if attrs['password'] != attrs['password2']:
        raise serializers.ValidationError({
            'password2': 'Passwords do not match.'
        })
    return attrs


def create_account(validated_data):
    validated_data.pop('password2')
    return User.objects.create_user(**validated_data)


def get_display_name(user):
    return user.get_full_name() or user.username
