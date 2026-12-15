from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

User = get_user_model()

def validate_email(value):
    """Check if the email is already registered."""
    
    if User.objects.filter(email__iexact=value).exists():
        raise serializers.ValidationError(
            "An account with this email already exists."
        )
    return value

def validate_password(value):
    """Apply Django's password validation rules (length, too common, all numbers...)."""

    password_validation.validate_password(value)

    return value

def validate_password_match(password, password2):
    """Raises ValidationError if the passwords do not match."""

    if password != password2:
        raise serializers.ValidationError(
            {'password2': 'Passwords do not match.'}
        )
    
    return True

def create_user(validated_data):
    """Creates a new user with a hashed password."""

    validated_data.pop("password2", None)

    return User.objects.create_user(**validated_data)