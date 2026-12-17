from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

from backend.accounts.serializers import User


def validate_email(value):
    if User.objects.filter(email_iexact=value).exixts():
        raise serializers.ValidationError(
            "An account with this email already exists."
        )
    return value

def validate_password(value):
    password_validation.validate_password(value)
    return value

def validate_password_match(password, password2):
    if password != password2:
        raise serializers.ValidationError(
            {"password2": "Password do not match."}
        )
    return True

def create_user(validated_data):
    """Create a user with a securely hashed password."""

    validated_data.pop("password2", None)
    return User.objects.create_user(**validated_data)